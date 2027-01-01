# 01 — Peran (versi sederhana)

## Kamu (operator)
- Menentukan **apa** yang dibangun dan **kenapa**.
- Menyetujui: perubahan arsitektur, database, login/keamanan, dependensi baru, dan rilis.
- Memilih di antara opsi desain yang disodorkan Claude Code.
- Tidak perlu membaca kode. Cukup membaca ringkasan + melihat bukti (screenshot/angka).

## Claude Code ($20)
- **Engineer utama**: menulis kode, test, menjalankan aplikasi, membuka PR.
- **Reviewer pekerjaan Grok Bot**: satu-satunya yang boleh memberi verdict "lulus" atas kode Grok Bot.
- Menulis `HANDOFF.md` saat kuota hampir habis.
- Memakai pstack (`/pstack:poteto-mode`) untuk disiplin kerja lauren tan.

## Grok Bot ($30)
- **Mandor**: mengubah ide kamu jadi brief yang jelas, mengingatkan yang tertunda, menjalankan routine (mis. cek PR, pantau rilis), menulis ringkasan.
- **Engineer cadangan**: hanya saat kuota Claude Code habis, hanya pekerjaan yang ada di `HANDOFF.md`.
- **Bukan** untuk kerja kreatif (aset, 3D, maskot 2D, gambar, video).

## Pembagian cepat

| Tugas | Siapa |
|---|---|
| Tulis fitur, refactor, perbaikan bug | Claude Code |
| Brief, ringkasan, pantau PR, routine, rilis | Grok Bot |
| Ambil alih koding saat kuota Claude habis | Grok Bot (hanya dari `HANDOFF.md`) |
| Review kode Grok Bot | Claude Code (wajib, pertama saat kuota aktif) |
| Desain visual, 3D, maskot, ikon, gambar | jalur kreatif terpisah (bukan kedua bot) |
| Keputusan produk, approve rilis | Kamu |
