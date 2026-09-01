#!/usr/bin/env python3
"""Validate the repository's probe, phase, receipt, link, and privacy invariants."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MAX_FILE_BYTES = 5 * 1024 * 1024
REQUIRED_ROOT = {
    "README.md",
    "QUEST.md",
    "CODEBOOK.md",
    "CONTRIBUTING.md",
    "NOTION.md",
}
REQUIRED_CANDIDATE_HEADINGS = {
    "## Normalized decision",
    "## Evidence status",
    "## Existing baseline",
    "## Probe access",
    "## Hard-gate status",
    "## Next evidence request",
}


def record(errors: list[str], condition: bool, message: str) -> None:
    if not condition:
        errors.append(message)


def local_markdown_links(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    links = re.findall(r"\[[^\]]+\]\(([^)]+)\)", text)
    return [
        link.split("#", 1)[0]
        for link in links
        if link
        and not link.startswith(("http://", "https://", "mailto:", "#"))
    ]


def validate_probe(probe_dir: Path, errors: list[str], seen_codes: set[str]) -> None:
    manifest = probe_dir / "probe.yaml"
    record(errors, manifest.is_file(), f"{probe_dir}: missing probe.yaml")
    if not manifest.is_file():
        return

    text = manifest.read_text(encoding="utf-8")
    code_match = re.search(r"^code:\s*(PR-\d{2})\s*$", text, re.MULTILINE)
    current_match = re.search(
        r"^current_phase:\s*$\n\s+code:\s*(PH-\d{2})\s*$",
        text,
        re.MULTILINE,
    )
    record(errors, code_match is not None, f"{manifest}: missing valid probe code")
    record(errors, current_match is not None, f"{manifest}: missing valid current phase")
    if code_match is None or current_match is None:
        return

    code = code_match.group(1)
    current_phase = current_match.group(1)
    record(errors, code not in seen_codes, f"duplicate probe code: {code}")
    seen_codes.add(code)
    expected_prefix = code.lower()
    record(
        errors,
        probe_dir.name.startswith(expected_prefix + "-"),
        f"{probe_dir.name}: directory does not match {code}",
    )

    phase_dirs = {p.name[:5].upper(): p for p in probe_dir.glob("ph-[0-9][0-9]-*")}
    record(
        errors,
        current_phase in phase_dirs,
        f"{probe_dir}: active phase directory {current_phase} does not exist",
    )

    phase_blocks = re.finditer(
        r"^\s{2}(PH-\d{2}):\s*$\n((?:^\s{4}.*(?:\n|$))*)",
        text,
        re.MULTILINE,
    )
    for block in phase_blocks:
        phase_code, body = block.group(1), block.group(2)
        status = re.search(r"^\s{4}status:\s*(\w+)\s*$", body, re.MULTILINE)
        receipt = re.search(r"^\s{4}receipt:\s*(.+?)\s*$", body, re.MULTILINE)
        if status and status.group(1) == "complete":
            record(errors, receipt is not None, f"{manifest}: {phase_code} complete without receipt")
            if receipt:
                record(
                    errors,
                    (probe_dir / receipt.group(1)).is_file(),
                    f"{manifest}: missing completed receipt {receipt.group(1)}",
                )

    active_dir = phase_dirs.get(current_phase)
    if current_phase == "PH-02" and active_dir:
        candidates = sorted((active_dir / "candidates").glob("D-[0-9][0-9]-*.md"))
        record(errors, 1 <= len(candidates) <= 3, f"{active_dir}: Phase 2 must contain 1–3 candidates")
        candidate_codes: set[str] = set()
        for candidate in candidates:
            candidate_code = candidate.name[:4]
            record(errors, candidate_code not in candidate_codes, f"duplicate candidate {candidate_code}")
            candidate_codes.add(candidate_code)
            candidate_text = candidate.read_text(encoding="utf-8")
            for heading in REQUIRED_CANDIDATE_HEADINGS:
                record(errors, heading in candidate_text, f"{candidate}: missing {heading}")


def main() -> int:
    errors: list[str] = []

    for name in REQUIRED_ROOT:
        record(errors, (ROOT / name).is_file(), f"missing root file: {name}")

    probes_root = ROOT / "probes"
    probe_dirs = sorted(p for p in probes_root.glob("pr-[0-9][0-9]-*") if p.is_dir())
    record(errors, bool(probe_dirs), "no probe directories found")
    seen_codes: set[str] = set()
    for probe_dir in probe_dirs:
        validate_probe(probe_dir, errors, seen_codes)

    blocked_names = {"private", "raw"}
    for path in ROOT.rglob("*"):
        if ".git" in path.parts:
            continue
        if path.is_dir() and path.name.lower() in blocked_names:
            errors.append(f"restricted directory present: {path.relative_to(ROOT)}")
        if path.is_file() and path.stat().st_size > MAX_FILE_BYTES:
            errors.append(f"file exceeds 5 MiB: {path.relative_to(ROOT)}")
        if path.is_file() and path.name.startswith(".env") and path.name != ".env.example":
            errors.append(f"environment file present: {path.relative_to(ROOT)}")

    for markdown in ROOT.rglob("*.md"):
        if ".git" in markdown.parts:
            continue
        for link in local_markdown_links(markdown):
            target = (markdown.parent / link).resolve()
            record(
                errors,
                target.exists(),
                f"{markdown.relative_to(ROOT)}: broken local link {link}",
            )

    if errors:
        print("Structure validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Structure validation passed: {len(probe_dirs)} probe(s), {len(seen_codes)} unique code(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())

