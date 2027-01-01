# 03 — Alur End-to-End: dari ide sampai aplikasi rilis

Ditulis untuk founder non-teknis. Setiap langkah menyebut siapa yang mengerjakan dan apa yang kamu lihat.

## 0. Ide (kamu)
Tulis 1 paragraf:
- masalah yang diselesaikan;
- siapa penggunanya;
- bagaimana kamu tahu itu berhasil (1–3 kriteria yang bisa dilihat).
Contoh: "Aplikasi catatan pengeluaran. Pengguna bisa tambah pengeluaran dalam 2 ketukan. Berhasil = data tersimpan dan muncul di daftar."

## 1. Brief (Grok Bot — mandor)
Grok Bot mengubah idemu jadi brief: tujuan, batasan, definisi selesai, bukti yang diminta. Kamu baca dan setujui. Template: `templates/brief.md`.

## 2. Desain (Claude Code)
- Kalau ada pilihan desain penting (struktur data, alur layar), Claude Code membuat 2–3 opsi berupa sketsa kode atau prototipe.
- Kamu memilih berdasarkan tampilan/penjelasan, bukan kode.
- Untuk perubahan besar, Claude Code menulis keputusan di `docs/adr/` (catatan keputusan arsitektur).

## 3. Kerja (Claude Code)
- Claude Code menulis kode + test.
- Menjalankan aplikasi dan mengambil bukti (screenshot, log, angka).
- Bekerja di branch terpisah; membuka PR lebih awal.

## 4. PR (Claude Code)
PR kecil dengan: alasan, perubahan, bukti, risiko, rollback. Template: `templates/pr.md`.

## 5. Review
- **Pekerjaan Claude Code** → diverifikasi oleh Grok Bot (mandor, cek bukti + test) dan CI. Untuk risiko tinggi → kamu.
- **Pekerjaan Grok Bot** → wajib direview Claude Code (lihat `02-failover-kuota.md`).
- Verdict ditulis dengan format `templates/verdict.md`.

## 6. Merge
- Risiko rendah + bukti lengkap + CI hijau → boleh otomatis.
- Risiko tinggi (arsitektur, database, auth, dependensi, CI, rilis) → **kamu** yang menyetujui.

## 7. Rilis (Grok Bot routine)
- Build versi baru, tandai dengan nomor versi.
- Rilis ke beta dulu (sebagian kecil pengguna / kamu sendiri), lalu stable.
- Pantau error; kalau ada masalah → rollback ke versi sebelumnya.
- Kamu menyetujui promosi ke stable.

## 8. Kalau kuota Claude Code habis di tengah jalan
Lihat `02-failover-kuota.md`. Singkatnya: Claude menulis `HANDOFF.md`, Grok Bot ambil alih terbatas, lalu Claude review duluan saat aktif kembali.

## Yang kamu lihat tiap tahap

| Tahap | Yang kamu baca/putuskan |
|---|---|
| Ide | tulis sendiri |
| Brief | setujui 1 halaman |
| Desain | pilih 1 dari 2–3 opsi (gambar/penjelasan) |
| Kerja | tidak perlu memantau |
| PR | lihat ringkasan + screenshot |
| Merge | hanya untuk risiko tinggi |
| Rilis | setujui promosi stable |

## Pencegahan kode berantakan (tanpa kamu perlu paham kode)
- Aturan "cari yang sudah ada sebelum membuat baru" ada di `AGENTS.md`.
- Dependensi baru butuh persetujuanmu.
- Perubahan struktur butuh catatan keputusan (`docs/adr/`).
- Cek otomatis di CI (test, lint, pemeriksaan struktur) dijalankan otomatis setiap PR.
