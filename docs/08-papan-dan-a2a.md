# 08 — Papan kerja (hub komunikasi) dan A2A (NORMATIVE)

## Ringkasan
Papan kerja adalah **hub komunikasi banyak arah** antara operator, Grok Bot, dan Claude Code.
Tidak ada server A2A atau soket antara bot. Yang menghubungkan mereka adalah **repo** (issue, PR, label, `HANDOFF.md`), dan papan web menampilkannya dalam satu halaman.

## Bus komunikasi (semua komunikasi terjadi di sini)

| Kanal | Ditulis oleh | Dibaca oleh | Tujuan |
|---|---|---|---|
| `HANDOFF.md` | Claude Code (sebelum kuota habis), Grok Bot (status) | Semua + operator | Serah terima kerja, batas izin, catatan review |
| Issue | Operator / Grok Bot (brief) | Semua | Definisi tugas, `BRIEF` |
| Pull request + komentar | Penulis, reviewer | Semua | Proposal, bukti, verdict, permintaan perbaikan |
| Label | Penulis/reviewer | Semua + CI + papan | `grokbot-authored`, `needs-human`, `stage-brief`, `stage-failover`, `stage-human`, `deps`, `security`, `breaking`, `creative` |
| `docs/adr/` | Claude Code | Semua | Keputusan arsitektur |

Aturan:
- State penting WAJIB ada di repo (R9). Chat bukan media durable.
- Agent yang ingin agent lain bertindak WAJIB menulis issue/PR/`HANDOFF.md`, bukan pesan chat.
- Operator dapat memberi arahan lewat issue atau komentar PR; itu tercatat dan dibaca semua agent.

## Papan web (WAJIB di setiap repo project)

Setiap repo project yang memakai amandemen ini WAJIB memiliki:
1. `scripts/board.py` (salin dari repo ini).
2. `.github/workflows/board.yml` (salin dari repo ini).
3. GitHub Pages aktif dengan source = GitHub Actions.
4. Secret `BOARD_PASSWORD` (minimal 12 karakter) di repo tersebut.

URL papan: `https://<owner>.github.io/<nama-repo>/`
Contoh (repo amandemen): https://neocortex-bot.github.io/agent-charter-amendment-01/

### Proteksi password (WAJIB)
- Isi papan dienkripsi AES-256-GCM. Kunci diturunkan dengan PBKDF2-SHA256 (200.000 iterasi) dari secret `BOARD_PASSWORD`.
- Halaman yang dipublikasikan hanya berisi halaman password + ciphertext. Tanpa password, isi papan tidak bisa dibaca.
- `scripts/board.py` MUST fail (exit 1) bila `BOARD_PASSWORD` tidak diset atau kurang dari 12 karakter. Dilarang mempublikasikan papan dalam bentuk plaintext.
- Password dipegang operator dan dibagikan hanya kepada Grok Bot dan Claude Code lewat kanal rahasia. Password MUST NOT ditulis di repo, PR, issue, chat publik, atau log.
- Mengganti password: perbarui secret `BOARD_PASSWORD`, jalankan ulang workflow `board`. Password lama tidak bisa lagi membuka papan baru.
- Papan TIDAK boleh berisi rahasia (token, kunci, data pribadi). Papan hanya memuat judul issue/PR, label, dan blok handoff.

### Kolom papan (7)
| Kolom | Arti |
|---|---|
| Backlog | Permintaan ada, belum ada brief |
| Brief siap | Brief disetujui, siap untuk Claude Code |
| Claude kerja | PR masih draft: Claude Code sedang bekerja |
| Review | PR siap direview |
| Failover: Grok Bot | Kuota Claude habis; Grok Bot mengerjakan item dari `HANDOFF.md` |
| Menunggu kamu | Butuh keputusan/persetujuan operator |
| Selesai | Sudah di-merge / ditutup |

Cara memindahkan kartu:
- Backlog → Brief siap: tambah label `stage-brief`.
- Brief siap → Claude kerja: buka PR draft.
- Claude kerja → Review: tandai PR siap direview.
- Ke mana pun → Failover: tambah label `stage-failover` atau `grokbot-authored`.
- Ke mana pun → Menunggu kamu: tambah label `needs-human` atau `stage-human`.
- Ke mana pun → Selesai: merge atau tutup.

Di bawah kolom ditampilkan blok `HANDOFF.md` terbaru.

### Papan ini bukan pengganti aturan
- Papan hanya tampilan. Sumber kebenaran tetap issue/PR/`HANDOFF.md` (dengan riwayat dan bukti).
- Merge tetap mengikuti `AGENTS.md` dan `docs/06`: verdict + CI hijau pada SHA yang sama.

## A2A (opsional, hanya bila operator meminta)
Bila suatu saat operator meminta bot berkomunikasi langsung lewat protokol, jalur yang didukung adalah standar A2A (Agent2Agent) melalui endpoint yang mendukung, atau MCP. Ini BUKAN bagian dari setup saat ini dan MUST NOT ditambahkan tanpa persetujuan operator.
