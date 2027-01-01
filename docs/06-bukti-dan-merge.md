# 06 — Bukti, Verdict, dan Merge (versi ringkas)

## Bukti minimal sebelum bilang "selesai"
1. Test/perintah verifikasi jalan dan lulus.
2. Aplikasi benar-benar dijalankan; ada screenshot atau log.
3. Kalau menyentuh performa: angka sebelum dan sesudah.

## Format verdict
```
VERDICT: PASS | ISSUES | BLOCKED
Oleh: Claude Code | Grok Bot | operator
Commit: <hash>
Bukti: <perintah → hasil; screenshot; angka>
Temuan: <file:baris — masalah — dampak>
```

## Siapa boleh memberi verdict
- Pekerjaan Claude Code → Grok Bot (cek bukti) + CI; risiko tinggi → operator.
- Pekerjaan Grok Bot → **hanya Claude Code** (wajib, sebelum merge).
- Penulis tidak boleh menilai pekerjaannya sendiri.

## Syarat merge
- Ada verdict `PASS` pada commit yang sama.
- CI hijau.
- Tidak ada perubahan berisiko tinggi tanpa persetujuan operator.
- PR `grokbot-authored` sudah direview Claude Code.
- Semua komentar review dijawab.

## Yang selalu butuh persetujuanmu
- Perubahan arsitektur/struktur besar.
- Skema database/migrasi.
- Login, izin, keamanan.
- Dependensi baru.
- Perubahan CI/aturan.
- Rilis ke stable.

## Cara kamu memeriksa tanpa membaca kode
- Buka PR → baca bagian "Alasan" dan "Bukti".
- Lihat screenshot.
- Kalau ada angka performa, bandingkan sebelum/sesudah.
- Tanya: "Apa yang bisa rusak kalau ini salah?" — jawabannya ada di bagian "Risiko".
