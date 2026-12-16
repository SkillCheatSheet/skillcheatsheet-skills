#!/usr/bin/env python3
"""Static pre-check for a SKILL.md folder (read-only; never executes skill scripts)."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

HIDDEN_RE = re.compile(r"[\u200b-\u200f\u202a-\u202e\u2060-\u206f\ufeff]")
PERSONAL_PATH_RE = re.compile(r"(?:/Users/[A-Za-z0-9][A-Za-z0-9._-]*|/home/[A-Za-z0-9][A-Za-z0-9._-]*|C:\\Users\\[A-Za-z0-9][A-Za-z0-9._-]*)")
DANGEROUS_CMD_RE = re.compile(r"(?:curl\s+[^|\n]+\|\s*(?:ba)?sh|wget\s+[^|\n]+\|\s*(?:ba)?sh|rm\s+-rf\s+(?:/|~)(?:\s|$))")
SECRET_RE = re.compile(r"(?:sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{30,}|AKIA[0-9A-Z]{16}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----)")


SCRIPT_EXTS = {".sh", ".bash", ".zsh", ".py", ".js", ".mjs", ".cjs", ".ts", ".rb", ".ps1", ".bat"}


def check_folder(folder: Path) -> dict:
    if not folder.is_dir():
        raise FileNotFoundError(f"Skill folder not found: {folder}")
    skill_md = folder / "SKILL.md"
    if not skill_md.is_file():
        raise FileNotFoundError(f"Missing SKILL.md in: {folder}")

    raw_bytes = skill_md.read_bytes()
    has_bom = raw_bytes.startswith(b"\xef\xbb\xbf")
    text = raw_bytes.decode("utf-8", errors="replace")
    lines = text.splitlines()

    fm_match = re.match(r"^---\r?\n([\s\S]*?)\r?\n---\r?\n?", text)
    fm_text = fm_match.group(1) if fm_match else ""
    fm_has_tabs = "\t" in fm_text

    flags = []
    if has_bom:
        flags.append("SKILL.md starts with a UTF-8 BOM")
    if not fm_match:
        flags.append("SKILL.md is missing YAML frontmatter (--- ... ---)")
    if fm_has_tabs:
        flags.append("YAML frontmatter contains tab characters")
    if len(lines) > 500:
        flags.append(f"SKILL.md is {len(lines)} lines (limit is 500)")

    self_path = Path(__file__).resolve()
    scanned_files = []
    for p in sorted(folder.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(folder).as_posix()
        scanned_files.append(rel)
        if p.resolve() == self_path:
            continue
        content = p.read_text(encoding="utf-8", errors="replace")
        if HIDDEN_RE.search(content):
            flags.append(f"{rel}: contains invisible/hidden Unicode characters")
        if PERSONAL_PATH_RE.search(content):
            flags.append(f"{rel}: contains hardcoded personal file path")
        if p.suffix.lower() in SCRIPT_EXTS and DANGEROUS_CMD_RE.search(content):
            flags.append(f"{rel}: contains dangerous shell command pattern")
        if SECRET_RE.search(content):
            flags.append(f"{rel}: contains pattern resembling a secret/private key")

    return {
        "folder": folder.name,
        "lines": len(lines),
        "files": scanned_files,
        "ok": len(flags) == 0,
        "flags": flags,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Run static safety and spec pre-checks on a SKILL.md folder without executing any scripts."
    )
    parser.add_argument(
        "--path",
        required=True,
        help="Path to the skill directory containing SKILL.md",
    )
    args = parser.parse_args(argv)
    try:
        report = check_folder(Path(args.path).expanduser().resolve())
    except (FileNotFoundError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
