# Amandemen 01 — Kerjasama Grok Bot ($30) + Claude Code ($20)

> **Untuk manusia (non-teknis).** Dokumen ini ringkasan. Yang mengikat agent adalah `AGENTS.md` + `docs/`. Angka harga Des 2026, bisa berubah.

## Kenapa dua bot
- **Claude Code ($20)** = tukang utama; kualitas kode terbaik, dan satu-satunya yang boleh meluluskan kode Grok Bot.
- **Grok Bot ($30)** = mandor (bikin brief, memantau, routine, rilis) sekaligus tukang cadangan saat kuota Claude Code (limit 5 jam) habis.
- Total $50/bulan.

## Lima aturan inti (versi manusia)
1. Claude Code menulis kode utama.
2. Grok Bot menulis kode hanya saat kuota Claude habis, hanya pekerjaan yang sudah ditulis di `HANDOFF.md`.
3. Begitu kuota Claude aktif, hal pertama = Claude mereview semua pekerjaan Grok Bot. Kode Grok Bot tidak boleh di-merge sebelum Claude meluluskan.
4. Grok Bot tidak untuk kerja kreatif (maskot 2D, 3D, aset, gambar, video).
5. Tidak ada merge tanpa bukti (test lulus + aplikasi benar-benar jalan + screenshot/log).

## Dokumen yang mengikat agent (bahasa normative)
- `AGENTS.md` — aturan induk. Semua aturan punya nomor (R1–R16), kata kunci MUST/MUST NOT.
- `CLAUDE.md` — urutan wajib Claude Code saat mulai sesi.
- `HANDOFF.md` — buku serah terima kuota (format wajib).
- `docs/01..08` — peran, failover, alur end-to-end, kerja kreatif, pstack, bukti & merge, **Dr. Eggbot**, **papan kerja & A2A**.
- **Papan kerja (web, terproteksi password)**: https://neocortex-bot.github.io/agent-charter-amendment-01/ — hub komunikasi operator, Grok Bot, Claude Code. Wajib ada di setiap repo project (R17, `docs/08`, `templates/board-setup.md`).
- `templates/` — brief, verdict, PR, handoff, aset kreatif.

## Dr. Eggbot — dipakai, tapi dibatasi

Karena kita berlangganan Grok Bot, Dr. Eggbot (bot bawaan pstack) tersedia. Ia **hanya** merancang bot dan routine (mis. routine harian `maintain-verification-skill`, atau bot penjaga PR). Ia **tidak** menulis kode produksi, tidak menilai PR, tidak merge, tidak memegang rahasia. Setiap routine yang ia buat harus tercatat di repo dan disetujui kamu sebelum aktif. Aturan lengkap: `docs/07-dr-eggbot.md`.

## Mulai dari nol
1. Buat repo aplikasi.
2. Salin `AGENTS.md`, `CLAUDE.md`, `HANDOFF.md` ke root repo itu.
3. Pasang plugin pstack di Claude Code dan di Grok Bot.
4. Isi `BRIEF` untuk fitur pertama (Grok Bot yang menulis, kamu setujui).
5. Biarkan Claude Code bekerja; saat kuota habis ikuti `docs/02-failover-kuota.md`.

## Catatan untuk agent yang membaca repo ini
Baca `AGENTS.md` lebih dulu. Jangan menebak bila ada yang tidak jelas: tulis ESCALATION ke operator.
