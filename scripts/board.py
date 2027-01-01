#!/usr/bin/env python3
"""Papan kerja terenkripsi dari issue + PR + HANDOFF.md.

Keamanan: isi papan dienkripsi AES-256-GCM; kunci diturunkan PBKDF2-SHA256
dari env BOARD_PASSWORD. Tanpa BOARD_PASSWORD skrip gagal (fail closed).
"""
import base64
import hashlib
import html
import json
import os
import sys
import urllib.request
from pathlib import Path

REPO = os.environ.get("GITHUB_REPOSITORY", "neocortex-bot/agent-charter-amendment-01")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
PASSWORD = os.environ.get("BOARD_PASSWORD", "")
OUT = Path("_site")
ITERATIONS = 200_000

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
    items, page = [], 1
    while True:
        batch = api(f"/issues?state=all&per_page=100&page={page}")
        items.extend(batch)
        if len(batch) < 100:
            break
        page += 1
    prs, page = {}, 1
    while True:
        batch = api(f"/pulls?state=all&per_page=100&page={page}")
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


def handoff_text():
    req = urllib.request.Request(
        f"https://api.github.com/repos/{REPO}/contents/HANDOFF.md",
        headers={
            "Authorization": f"Bearer {TOKEN}",
            "Accept": "application/vnd.github.raw",
            "User-Agent": "charter-board",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        text = r.read().decode("utf-8", "replace")
    blocks = [b for b in text.split("\n## Handoff ") if b.strip()]
    return ("## Handoff " + blocks[-1]) if blocks else "Tidak ada handoff."


def render(board):
    cols = []
    for name, desc in STAGES:
        cards = []
        for it in board.get(name, []):
            badges = "".join(
                f'<span class="badge">{html.escape(l["name"])}</span>'
                for l in it.get("labels", [])
            )
            kind = "PR" if "pull_request" in it else "Issue"
            cards.append(
                f'<a class="card" href="{html.escape(it["html_url"])}" target="_blank" rel="noopener">'
                f'<b>#{it["number"]} {html.escape(it["title"])}</b>'
                f'<div class="meta">{kind} · {it["state"]}</div>{badges}</a>'
            )
        if not cards:
            cards.append('<div class="empty">kosong</div>')
        cols.append(
            f'<section class="col"><h2>{html.escape(name)}</h2>'
            f'<p class="desc">{html.escape(desc)}</p>{"".join(cards)}</section>'
        )
    return (
        '<!doctype html><html lang="id"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        "<title>Papan Kerja</title><style>"
        "body{font-family:system-ui,sans-serif;margin:0;padding:20px;background:#f6f8fa;color:#1f2328}"
        "h1{margin:0 0 4px}.sub{color:#59636e;margin:0 0 20px}"
        ".grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px}"
        ".col{background:#fff;border:1px solid #d0d7de;border-radius:10px;padding:12px}"
        ".col h2{font-size:14px;margin:0 0 4px}.desc{font-size:11px;color:#59636e;margin:0 0 10px}"
        ".card{display:block;border:1px solid #d0d7de;border-radius:8px;padding:8px;margin-bottom:8px;"
        "text-decoration:none;color:inherit;background:#f6f8fa}"
        ".card b{font-size:13px}.meta{font-size:11px;color:#59636e}"
        ".badge{display:inline-block;font-size:10px;background:#ddf4ff;color:#0969da;"
        "border-radius:10px;padding:1px 6px;margin:4px 4px 0 0}"
        ".empty{font-size:12px;color:#8c959f;padding:6px}"
        "pre{background:#fff;border:1px solid #d0d7de;border-radius:10px;padding:12px;"
        "font-size:12px;overflow:auto;max-height:420px}"
        "</style></head><body><h1>Papan Kerja</h1>"
        '<p class="sub">Terproteksi. Diperbarui otomatis dari issue dan pull request.</p>'
        f'<div class="grid">{"".join(cols)}</div>'
        '<h2 style="margin-top:24px">Handoff terakhir</h2>'
        f"<pre>{html.escape(handoff_text()[:4000])}</pre>"
        "</body></html>"
    )


PAGE = """<!doctype html>
<html lang="id"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Papan Kerja</title>
<style>
body{font-family:system-ui,sans-serif;margin:0;display:flex;min-height:100vh;align-items:center;justify-content:center;background:#f6f8fa;color:#1f2328}
.box{background:#fff;border:1px solid #d0d7de;border-radius:12px;padding:24px;max-width:420px;width:100%%}
h1{font-size:18px;margin:0 0 8px}p{font-size:13px;color:#59636e}
input{width:100%%;box-sizing:border-box;padding:10px;border:1px solid #d0d7de;border-radius:8px;font-size:14px}
button{margin-top:10px;width:100%%;padding:10px;border:0;border-radius:8px;background:#1f883d;color:#fff;font-size:14px;cursor:pointer}
.err{color:#cf222e;font-size:13px;margin-top:8px}
</style></head><body>
<div class="box" id="gate">
<h1>Papan Kerja</h1>
<p>Halaman ini terenkripsi. Masukkan password untuk membuka.</p>
<input id="pw" type="password" autocomplete="current-password" placeholder="Password">
<button id="go">Buka</button>
<div class="err" id="err"></div>
</div>
<script>
const DATA = __DATA__;
function b64(s){const bin=atob(s);const out=new Uint8Array(bin.length);for(let i=0;i<bin.length;i++)out[i]=bin.charCodeAt(i);return out;}
async function openBoard(pw){
  const enc=new TextEncoder();
  const keyMat=await crypto.subtle.importKey('raw',enc.encode(pw),'PBKDF2',false,['deriveKey']);
  const key=await crypto.subtle.deriveKey({name:'PBKDF2',salt:b64(DATA.salt),iterations:DATA.iter,hash:'SHA-256'},keyMat,{name:'AES-GCM',length:256},false,['decrypt']);
  const plain=await crypto.subtle.decrypt({name:'AES-GCM',iv:b64(DATA.iv)},key,b64(DATA.ct));
  return new TextDecoder().decode(plain);
}
document.getElementById('go').addEventListener('click',async()=>{
  const err=document.getElementById('err');err.textContent='';
  try{
    const html=await openBoard(document.getElementById('pw').value);
    document.open();document.write(html);document.close();
  }catch(e){err.textContent='Password salah.';}
});
document.getElementById('pw').addEventListener('keydown',e=>{if(e.key==='Enter')document.getElementById('go').click();});
</script></body></html>"""


def encrypt(plain: str):
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM

    salt = os.urandom(16)
    iv = os.urandom(12)
    key = hashlib.pbkdf2_hmac("sha256", PASSWORD.encode("utf-8"), salt, ITERATIONS, dklen=32)
    ct = AESGCM(key).encrypt(iv, plain.encode("utf-8"), None)
    return {
        "salt": base64.b64encode(salt).decode(),
        "iv": base64.b64encode(iv).decode(),
        "ct": base64.b64encode(ct).decode(),
        "iter": ITERATIONS,
    }


if __name__ == "__main__":
    if not PASSWORD:
        print("FAIL: BOARD_PASSWORD secret is not set; refusing to publish a plaintext board.", file=sys.stderr)
        sys.exit(1)
    if len(PASSWORD) < 12:
        print("FAIL: BOARD_PASSWORD must be at least 12 characters.", file=sys.stderr)
        sys.exit(1)
    OUT.mkdir(exist_ok=True)
    inner = render(fetch_board())
    data = encrypt(inner)
    (OUT / "index.html").write_text(PAGE.replace("__DATA__", json.dumps(data)), encoding="utf-8")
    print("encrypted board written:", (OUT / "index.html").stat().st_size, "bytes")
