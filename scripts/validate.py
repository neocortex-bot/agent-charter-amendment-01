#!/usr/bin/env python3
"""Validasi dokumen: berkas wajib ada, tautan internal valid, tidak ada pola rahasia."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED = [
    "AGENTS.md", "CLAUDE.md", "HANDOFF.md", "README.md",
    "docs/01-peran.md", "docs/02-failover-kuota.md", "docs/03-alur-end-to-end.md",
    "docs/04-kerja-kreatif.md", "docs/05-pakai-pstack-lauren.md", "docs/06-bukti-dan-merge.md",
    "docs/07-dr-eggbot.md", "docs/08-papan-dan-a2a.md", "scripts/board.py",
    ".github/workflows/board.yml", "templates/board-setup.md",
    "templates/brief.md", "templates/verdict.md", "templates/pr.md", "templates/handoff.md",
    "templates/creative-asset.md",
]
SECRET = [re.compile(p) for p in (
    r"sk-[A-Za-z0-9]{20,}", r"ghp_[A-Za-z0-9]{20,}", r"AKIA[0-9A-Z]{16}",
    r"-----BEGIN (RSA |EC )?PRIVATE KEY-----",
)]
LINK = re.compile(r"\[[^\]]+\]\(([^)]+)\)")

errors = []
for rel in REQUIRED:
    if not (ROOT / rel).exists():
        errors.append(f"missing required file: {rel}")

for path in ROOT.rglob("*.md"):
    text = path.read_text(encoding="utf-8")
    for pat in SECRET:
        if pat.search(text):
            errors.append(f"secret-like pattern in {path.relative_to(ROOT)}")
    for target in LINK.findall(text):
        if target.startswith(("http://", "https://", "#", "mailto:")):
            continue
        target = target.split("#")[0]
        if target and not (path.parent / target).exists():
            errors.append(f"broken link in {path.relative_to(ROOT)}: {target}")

if errors:
    print("\n".join(errors)); sys.exit(1)
print(f"ok: {len(REQUIRED)} required files present, links and secrets clean")
