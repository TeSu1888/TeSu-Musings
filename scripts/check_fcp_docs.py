#!/usr/bin/env python3
"""Structural checks for the FCP documentation; not an AI behavior test."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = {
    "README.md", "FIRST_CONVERSATION_PROTOCOL.md", "FCP_QUICK_START.md",
    "STARTER_PROMPT.md", "WORKING_AGREEMENT.md", "PRIVACY_AND_PUBLICATION.md",
    "AI_AGENT_WALL.md", "FCP_AGENT_COMPLIANCE_TESTS.md",
}

def main():
    ok = True
    missing = sorted(name for name in REQUIRED if not (ROOT / name).is_file())
    if missing:
        print("FAIL: missing required files: " + ", ".join(missing))
        ok = False
    else:
        print("PASS: required FCP documents exist")

    protocol_path = ROOT / "FIRST_CONVERSATION_PROTOCOL.md"
    if protocol_path.is_file():
        protocol = protocol_path.read_text(encoding="utf-8")
        principles = re.findall(r"^\d+\. \*\*[^\n]+?\*\*", protocol, re.M)
        if len(principles) == 8:
            print("PASS: protocol contains eight numbered core principles")
        else:
            print(f"FAIL: expected eight numbered core principles; found {len(principles)}")
            ok = False
        for heading in (
            "## Purpose", "## Core principles", "## Three-layer operating model",
            "### Layer 1 — Essential session establishment",
            "### Layer 2 — Task-dependent source orientation",
            "### Layer 3 — Meaningful contribution and continuity",
            "## Review and improvement", "## Scope and limitations",
        ):
            if heading not in protocol:
                print(f"FAIL: protocol is missing heading: {heading}")
                ok = False
        for phrase in ("Memory is sacred", "conversation-level attribution"):
            if phrase not in protocol:
                print(f"FAIL: protocol is missing required concept: {phrase}")
                ok = False

    broken = []
    link_pattern = re.compile(r"!?(?:\[[^\]]*\])\(([^)]+)\)")
    for md in ROOT.rglob("*.md"):
        if ".git" in md.parts:
            continue
        content = md.read_text(encoding="utf-8")
        for raw in link_pattern.findall(content):
            target = raw.strip().split()[0].strip("<>")
            if not target or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target) or target.startswith("//"):
                continue
            target = target.split("#", 1)[0].split("?", 1)[0]
            if not target:
                continue
            if not (md.parent / target).resolve().exists():
                broken.append(f"{md.relative_to(ROOT)} -> {target}")
    if broken:
        print("FAIL: broken local Markdown links: " + "; ".join(broken))
        ok = False
    else:
        print("PASS: local Markdown links resolve")

    if not ok:
        return 1
    print("All structural FCP documentation checks passed.")
    print("These checks do not certify AI-agent behavioral compliance.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
