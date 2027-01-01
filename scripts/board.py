#!/usr/bin/env python3
"""Bangun papan HTML statis dari issue + PR + HANDOFF.md. Tanpa dependensi eksternal."""
import html
import json
import os
import urllib.request
from pathlib import Path

REPO = os.environ.get("GITHUB_REPOSITORY", "neocortex-bot/agent-charter-amendment-01")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
OUT = Path("_site")
OUT.mkdir(exist_ok=True)

STAGES = [
    ("Backlog", "Semua permintaan yang belum punya brief."),
    ("Brief siap", "Brief sudah disetujui; siap dikerjakan Claude Code."),
    ("Claude kerja", "PR draft: Claude Code sedang mengerjakan."),
    ("Review", "PR siap direview (bukan draft)."),
    ("Failover: Grok Bot", "Kuota Claude habis; Grok Bot mengerjakan item dari HANDOFF.md."),
    ("Menunggu kamu", "Butuh keputusan/persetujuan operator."),
    ("Selesai", "Sudah di-merge / ditutup."),
]

def api(path):
    req = urllib.request.Request(
        f"https://api.github.com/repos/{REPO}{path}",
        headers={
            "Authorization": f"Bearer {TOKEN}",
            "Accept": "application/vnd.github+json",
            "User-Agent": "charter-board",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

def label_names(item):
    return {l["name"] for l in item.get("labels", [])}

def stage_of(item):
    labels = label_names(item)
    is_pr = "pull_request" in item
    if item.get("state") == "closed":
        return "Selesai"
    if labels & {"failover", "grokbot-authored", "stage-failover"}:
        return "Failover: Grok Bot"
    if "needs-human" in labels or "stage-human" in labels:
        return "Menunggu kamu"
    if is_pr:
        return "Claude kerja" if item.get("draft") else "Review"
    if labels & {"stage-brief", "brief-ready"}:
        return "Brief siap"
    return "Backlog"

def fetch_board():
    items = []
    page = 1
    while True:
        batch = api(f"/issues?state=all&per_page=100&page={page}")
        if not batch:
            break
        items.extend(batch)
        if len(batch) < 100:
            break
        page += 1
    # draft flag + merged status for PRs
    prs = {}
    page = 1
    while True:
        batch = api(f"/pulls?state=all&per_page=100&page={page}")
        if not batch:
            break
        for p in batch:
            prs[p["number"]] = p
        if len(batch) < 100:
            break
        page += 1
    board = {name: [] for name, _ in STAGES}
    for it in items:
        if "pull_request" in it:
            p = prs.get(it["number"])
            if p:
                it["draft"] = p.get("draft", False)
                if p.get("merged_at"):
                    it["state"] = "closed"
        board[stage_of(it)].append(it)
    return board

def handoff_html():
    req = urllib.request.Request(
        f"https://api.github.com/repos/{REPO}/contents/HANDOFF.md",
        headers={"Authorization": f"Bearer {TOKEN}", "Accept": "application/vnd.github.raw", "User-Agent": "charter-board"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        text = r.read().decode("utf-8", "replace")
    blocks = [b for b in text.split("\n## Handoff ") if b.strip()]
    latest = "## Handoff " + blocks[-1] if blocks else "Tidak ada handoff."
    return f"<pre>{html.escape(latest[:4000])}</pre>"

def render(board):
    cols = []
    for name, desc in STAGES:
        cards = []
        for it in board.get(name, []):
            labels = it.get("labels", [])
            badges = "".join(
                f'<span class="badge">{html.escape(l["name"])}</span>' for l in labels
            )
            kind = "PR" if "pull_request" in it else "Issue"
            cards.append(
                f'<a class="card" href="{html.escape(it["html_url"])}" target="_blank">'
                f'<b>#{it["number"]} {html.escape(it["title"])}</b>'
                f'<div class="meta">{kind} · {it["state"]}</div>{badges}</a>'
            )
        if not cards:
            cards.append('<div class="empty">kosong</div>')
        cols.append(
            f'<section class="col"><h2>{html.escape(name)}</h2><p class="desc">{html.escape(desc)}</p>{"".join(cards)}</section>'
        )
    return f"""<!doctype html>
<html lang="id"><head><meta charset="utf-8"><title>Papan Kerja</title>
<style>
 body{{font-family:system-ui,sans-serif;margin:0;padding:20px;background:#f6f8fa;color:#1f2328}}
 h1{{margin:0 0 4px}} .sub{{color:#59636e;margin:0 0 20px}}
 .grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px}}
 .col{{background:#fff;border:1px solid #d0d7de;border-radius:10px;padding:12px}}
 .col h2{{font-size:14px;margin:0 0 4px}} .desc{{font-size:11px;color:#59636e;margin:0 0 10px}}
 .card{{display:block;border:1px solid #d0d7de;border-radius:8px;padding:8px;margin-bottom:8px;text-decoration:none;color:inherit;background:#f6f8fa}}
 .card b{{font-size:13px}} .meta{{font-size:11px;color:#59636e}}
 .badge{{display:inline-block;font-size:10px;background:#ddf4ff;color:#0969da;border-radius:10px;padding:1px 6px;margin:4px 4px 0 0}}
 .empty{{font-size:12px;color:#8c959f;padding:6px}}
 pre{{background:#fff;border:1px solid #d0d7de;border-radius:10px;padding:12px;font-size:12px;overflow:auto;max-height:420px}}
</style></head><body>
<h1>Papan Kerja</h1>
<p class="sub">Diperbarui otomatis dari issue dan pull request. Klik kartu untuk membuka.</p>
<div class="grid">{''.join(cols)}</div>
<h2 style="margin-top:24px">Handoff terakhir</h2>
{handoff_html()}
</body></html>"""

if __name__ == "__main__":
    board = fetch_board()
    (OUT / "index.html").write_text(render(board), encoding="utf-8")
    print("board written:", sum(len(v) for v in board.values()), "items")
