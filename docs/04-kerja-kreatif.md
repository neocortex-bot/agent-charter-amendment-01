# 04 — Kerja Kreatif Bukan untuk Grok Bot

## Yang dimaksud kerja kreatif
Aset visual dan materi kreatif, misalnya:
- maskot 2D, ikon, ilustrasi, logo;
- model 3D, tekstur, animasi;
- gambar pemasaran, video, voice-over, musik;
- aset UI dekoratif (background, hero image).

## Aturan
- **Grok Bot tidak mengerjakan** kerja kreatif, juga saat mode engineer cadangan.
- Claude Code juga tidak mengerjakan kerja kreatif; keduanya alat koding.
- Kerja kreatif berjalan di jalur terpisah dengan alat khusus (alat gambar/3D/audio yang kamu pilih) dan disimpan di folder aset repo.

## Cara memasukkan aset ke repo
1. Aset dibuat di jalur kreatif terpisah, disimpan di `assets/` dengan nama jelas.
2. Masukkan ke repo lewat PR biasa (boleh oleh Claude Code) dengan:
   - sumber/catatan pembuatan (alat, prompt, lisensi);
   - ukuran dan format yang disepakati (mis. SVG untuk ikon, PNG untuk maskot);
   - bukti tampilan di aplikasi (screenshot).
3. PR aset tidak boleh mengubah logika kode.

## Lisensi dan hak
- Catat lisensi tiap aset (terutama yang dibuat dengan alat AI atau dibeli).
- Jangan memasukkan aset tanpa hak pakai yang jelas.

## Kenapa dipisah
Kerja kreatif punya alur berbeda (iterasi visual, selera, hak cipta) dan tidak cocok dengan alur kode/test. Memisahkannya mencegah Grok Bot/Claude Code membuat aset sembarangan yang tidak bisa diverifikasi dengan test.
