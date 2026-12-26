#!/usr/bin/env python3
"""Check links, reachability, entry-point size, and public-data safety of this baseline."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ENTRY = ROOT / "AGENTS.md"
GUIDANCE_DIRS = ("instructions", "workflows")
# Images and PDFs are the only files skipped; any other non-UTF-8 file fails, so nothing evades the scan.
BINARY_SUFFIXES = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".pdf"}

# The root loads on every task, so it stays small.
ENTRY_BUDGET = {"lines": 60, "words": 900, "bytes": 6_500}

FORBIDDEN_PATTERNS = {
    "private key header": re.compile(r"-----BEGIN (?:RSA |OPENSSH |EC |DSA )?PRIVATE KEY-----"),
    "github token": re.compile(r"gh[pousr]_[A-Za-z0-9_]{20,}"),
    "github fine-grained pat": re.compile(r"github_pat_[A-Za-z0-9_]{30,}"),
    "aws access key id": re.compile(r"AKIA[0-9A-Z]{16}"),
    "slack token": re.compile(r"xox[baprs]-[A-Za-z0-9-]{20,}"),
    "generic secret assignment": re.compile(
        r"(?i)(api[_-]?key|token|secret|password)\s*[:=]\s*['\"]?[A-Za-z0-9_./+-]{24,}"
    ),
    "private unix home": re.compile(r"/home/[a-z][a-z0-9_-]{0,31}(?![A-Za-z0-9_-])"),
    "private macos home": re.compile(
        r"/Users/(?!Shared\b|Guest\b)[A-Za-z][A-Za-z0-9_-]{0,31}(?![A-Za-z0-9_-])"
    ),
    "private windows home": re.compile(
        r"(?i)[A-Za-z]:[\\/]+Users[\\/]+(?!Public\b|Default\b)[A-Za-z][A-Za-z0-9 ._-]{0,63}"
    ),
}

# Each pattern must catch a real-looking sample and pass its placeholder.
PATTERN_SELF_TESTS = [
    ("private key header", True, "-----BEGIN RSA PRIVATE" + " KEY-----"),
    ("github token", True, "ghp" + "_" + "a" * 24),
    ("github fine-grained pat", True, "github_pat" + "_" + "a" * 30),
    ("aws access key id", True, "AKIA" + "0" * 16),
    ("slack token", True, "xoxb" + "-" + "0" * 24),
    ("generic secret assignment", True, "api_key" + " = \"" + "A" * 30 + "\""),
    ("private unix home", True, "/home/" + "alice/project"),
    ("private unix home", False, "/home/" + "<username>/project"),
    ("private macos home", True, "/Users/" + "alice/project"),
    ("private macos home", False, "/Users/" + "Shared/media"),
    ("private windows home", True, "C:" + "\\Users\\" + "alice"),
    ("private windows home", False, "C:" + "\\Users\\" + "Public\\shared"),
]

MARKDOWN_LINK = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
CODE_PATH = re.compile(r"`([\w./-]+\.md)`")
HEADING = re.compile(r"^#{1,6}\s+(.+?)\s*#*$", re.MULTILINE)


def anchors(text: str) -> set[str]:
    """GitHub-style heading slugs (duplicate-heading suffixes not needed here)."""
    return {re.sub(r"[^\w\- ]", "", h.strip().lower()).replace(" ", "-") for h in HEADING.findall(text)}


def is_inside_root(path: Path) -> bool:
    try:
        path.relative_to(ROOT)
    except ValueError:
        return False
    return True


def local_links(path: Path, text: str) -> list[tuple[str, Path, str]]:
    links = []
    for raw in MARKDOWN_LINK.findall(text):
        target, _, fragment = raw.strip().partition("#")
        if "://" in target or target.startswith("mailto:"):
            continue
        links.append((raw, (path.parent / target).resolve() if target else path, fragment))
    return links


def references(path: Path, text: str) -> set[Path]:
    """Guidance files a reader of `path` is routed to, by link or by a backticked path."""
    found = {target for _, target, _ in local_links(path, text) if target.is_file()}
    for name in CODE_PATH.findall(text):
        for base in (path.parent, ROOT):
            candidate = (base / name).resolve()
            if candidate.is_file() and is_inside_root(candidate):
                found.add(candidate)
    return found


def unreachable(texts: dict[Path, str]) -> list[Path]:
    seen, queue = {ENTRY}, [ENTRY]
    while queue:
        current = queue.pop()
        for target in references(current, texts.get(current, "")):
            if target in texts and target not in seen:
                seen.add(target)
                queue.append(target)
    guidance = [p for p in texts if p.relative_to(ROOT).parts[0] in GUIDANCE_DIRS]
    return sorted(p for p in guidance if p not in seen)


def main() -> int:
    failures: list[str] = []

    for name, expected, sample in PATTERN_SELF_TESTS:
        if bool(FORBIDDEN_PATTERNS[name].search(sample)) != expected:
            failures.append(f"privacy pattern self-test failed: {name}")

    texts: dict[Path, str] = {}
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or ".git" in path.relative_to(ROOT).parts or "__pycache__" in path.parts:
            continue
        rel = path.relative_to(ROOT).as_posix()
        if path.suffix.lower() in BINARY_SUFFIXES:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            failures.append(f"{rel}: not valid UTF-8, so the privacy scan cannot read it")
            continue
        for name, pattern in FORBIDDEN_PATTERNS.items():
            if pattern.search(text):
                failures.append(f"{rel}: forbidden public-data pattern: {name}")
        if path.suffix == ".md":
            texts[path] = text

    for path, text in texts.items():
        rel = path.relative_to(ROOT).as_posix()
        for raw, target, fragment in local_links(path, text):
            if not is_inside_root(target):
                failures.append(f"{rel}: local link escapes repository: {raw}")
            elif not target.is_file():
                failures.append(f"{rel}: broken local link {raw}")
            elif fragment and target.suffix == ".md" and fragment not in anchors(texts.get(target, "")):
                failures.append(f"{rel}: link to a missing heading {raw}")

    entry = texts.get(ENTRY, "")
    size = {"lines": len(entry.splitlines()), "words": len(entry.split()), "bytes": len(entry.encode("utf-8"))}
    over = [f"{size[k]} {k} (max {v})" for k, v in ENTRY_BUDGET.items() if size[k] > v]
    if over:
        failures.append("AGENTS.md exceeds entry-point budget: " + ", ".join(over))

    for path in unreachable(texts):
        failures.append(f"{path.relative_to(ROOT).as_posix()}: not reachable from AGENTS.md, so agents never load it")

    if failures:
        print("AGENTS checks failed:\n", file=sys.stderr)
        for failure in failures:
            print(f"- {failure}", file=sys.stderr)
        return 1

    print(f"AGENTS checks passed ({len(texts)} Markdown files).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
