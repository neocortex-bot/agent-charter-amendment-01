# Amandemen 01 — Kerjasama Grok Bot ($30) + Claude Code ($20)

Dokumen ini **amandemen** atas `neocortex-bot/agent-charter`. Untuk founder non-teknis: semua aturan penting ada di sini, ditulis singkat. Bila bertentangan, dokumen ini yang berlaku untuk susunan Grok Bot + Claude Code.

## Anggaran

| Peran | Produk | Harga |
|---|---|---|
| Engineer utama + reviewer | Claude Code (Claude Pro) | $20/bulan |
| Mandor + engineer cadangan + routine | Grok Bot (X Premium / Grok Bot Premium) | $30/bulan |
| **Total** | | **$50/bulan** |

Catatan: di Grok Build/Grok Bot, model Claude (Opus) adalah model pihak ketiga yang ditagih per token dari kredit. Saat Grok Bot mengambil alih engineering, ia memakai **model Grok yang sudah termasuk langganan**, bukan Opus.

## Tiga pelaku

- **Kamu (operator)** — memutuskan arah, menyetujui hal berisiko, mempromosikan rilis.
- **Claude Code** — menulis kode utama, dan **satu-satunya yang memberi verdict review atas pekerjaan Grok Bot**.
- **Grok Bot** — mandor (menyusun brief, mengawasi, menjalankan routine), dan **engineer cadangan** saat kuota Claude Code habis.

## Lima aturan emas

1. **Claude Code adalah penulis kode utama.** Semua fitur, refactor, perbaikan bug dikerjakan Claude Code lebih dulu.
2. **Grok Bot mengerjakan engineering hanya saat kuota Claude Code habis** (limit 5 jam). Pekerjaan yang diambil harus sudah tertulis di `HANDOFF.md`.
3. **Saat kuota Claude Code aktif kembali, hal pertama yang dilakukan Claude Code adalah mereview semua pekerjaan Grok Bot** — sebelum melanjutkan pekerjaan lain. Pekerjaan Grok Bot tidak boleh di-merge sebelum direview Claude.
4. **Grok Bot bukan untuk kerja kreatif**: aset, 3D model, maskot 2D, gambar, video, ikon, ilustrasi. Itu jalan lewat jalur terpisah (lihat `docs/04-kerja-kreatif.md`).
5. **Tidak ada merge tanpa bukti + verdict.** Definisi "selesai" = ada bukti nyata (test + bukti aplikasi berjalan), bukan "seharusnya jalan".

## Alur besar (9 langkah)

1. **Ide** → kamu tulis 1 paragraf: masalah + hasil yang ingin dilihat.
2. **Mandor menyusun brief** (Grok Bot): tujuan, batasan, definisi selesai, bukti yang diminta.
3. **Desain** (Claude Code): kalau ada pilihan desain, Claude membuat 2–3 opsi kode/sketsa, kamu pilih.
4. **Kerja** (Claude Code): kode + jalankan test + bukti aplikasi.
5. **PR** (Claude Code): kecil, satu perubahan, ada bagian alasan + bukti + rollback.
6. **Review** (Grok Bot sebagai mandor/verifier awal; atau verifier terpisah): cek bukti, ulang test.
7. **Merge**: risiko rendah → otomatis bila bukti + CI hijau; risiko tinggi → kamu yang setujui.
8. **Rilis** (Grok Bot routine): build, beta, pantau, rollback bila ada error.
9. **Kalau kuota Claude habis** → lompat ke `docs/02-failover-kuota.md`.

## Mulai dari nol

1. Buat repo aplikasi.
2. Salin `AGENTS.md`, `CLAUDE.md`, `HANDOFF.md` ke repo itu.
3. Instal plugin pstack di Claude Code dan di Grok Bot (`docs/05-pakai-pstack-lauren.md`).
4. Jalankan langkah 1–3 di atas untuk fitur pertama.

## Isi repo

- `AGENTS.md` — aturan induk untuk semua agent (dibaca Claude Code, Grok Bot, subagent).
- `CLAUDE.md` — pintu masuk Claude Code.
- `HANDOFF.md` — buku serah terima kuota (diisi Claude Code, dibaca Grok Bot).
- `docs/01-peran.md`, `02-failover-kuota.md`, `03-alur-end-to-end.md`, `04-kerja-kreatif.md`, `05-pakai-pstack-lauren.md`, `06-bukti-dan-merge.md`
- `templates/` — brief, verdict, PR, handoff.
