# 05 — Memakai pstack (workflow Lauren Tan) secara praktis

pstack adalah kumpulan skill milik Lauren Tan (open source, MIT) yang membuat agent bekerja disiplin: verifikasi dulu, prototipe untuk desain, rencana per PR kecil, dan verifikasi mandiri.

## Prinsip inti pstack yang kita pakai
1. **Verifikasi adalah segalanya** — agent harus bisa membuktikan kerjanya sendiri.
2. **CLI kontrol** — satu alat kecil untuk menggerakkan aplikasi (buka, klik, screenshot, baca log) agar agent bisa menguji.
3. **Peta fitur** — daftar fitur aplikasi dan cara mencapainya, agar agent tidak buta konteks.
4. **Prototipe dulu** untuk keputusan desain, bukan dokumen abstrak.
5. **Rencana = bukti** — setiap butir rencana punya cara membuktikan.
6. **Perluas yang ada sebelum membuat baru**; jangan menerima desain pertama.

## Di Claude Code
```bash
/plugin marketplace add cursor/plugins
/plugin install pstack@cursor-plugins
/pstack:setup-pstack
```
Lalu untuk pekerjaan serius:
```
/pstack:poteto-mode <tugas>
```
Skill penting:
- `/pstack:create-verification-skill` — sekali per aplikasi, membuat CLI kontrol + peta fitur.
- `/pstack:maintain-verification-skill` — rutin merawat peta/CLI.
- `/pstack:architect` — untuk perubahan lintas file: beberapa kandidat desain lalu dipilih.
- `/pstack:swarm` — banyak verifier paralel.

## Di Grok Bot
Grok Bot mendukung plugin pstack langsung (native). Pasang plugin pstack di Grok Bot, lalu pakai `/poteto-mode` untuk pekerjaan yang butuh rigor.
Saat Grok Bot menjadi engineer cadangan, ia **wajib** memakai `/poteto-mode` dan skill verifikasi aplikasi yang sama.

## Yang tetap kita tambahkan di atas pstack
- `AGENTS.md` + `HANDOFF.md` (aturan kerjasama dua bot).
- Label `grokbot-authored` + kewajiban review Claude Code.
- Batas kerja kreatif.
- Persetujuan operator untuk risiko tinggi.

## Yang dilewati (terlalu berat untuk solo founder)
- Swarm cloud skala besar.
- Otomasi Cursor/Grok Bot yang rumit.
- Bot review eksternal tambahan (Macroscope dan sejenisnya) — opsional, bukan syarat.
