# 02 — Failover Kuota (jantung amandemen ini)

## Kenapa
Claude Pro punya batas pemakaian 5 jam + mingguan. Saat habis, pekerjaan tidak boleh berhenti total — tetapi kualitas tidak boleh turun. Karena itu Grok Bot mengambil alih **secara terbatas**, lalu Claude Code wajib mengaudit.

## Saat kuota Claude Code hampir habis
1. Claude Code menyelesaikan langkah yang sedang berjalan (jangan berhenti di tengah edit).
2. Claude Code memperbarui `HANDOFF.md`:
   - status, branch, PR terbuka;
   - daftar pekerjaan yang **boleh** diambil Grok Bot (kecil, jelas, ada definisi selesai);
   - daftar area yang **tidak boleh** disentuh;
   - catatan untuk review nanti.
3. Commit + push `HANDOFF.md` ke branch kerja (atau buat PR draft).
4. Beri tahu operator: "kuota habis, handoff siap".

## Saat kuota Claude Code habis (mode Grok Bot)
Grok Bot:
1. Membaca `HANDOFF.md` dan `AGENTS.md`.
2. Hanya mengambil item di daftar "boleh dikerjakan". Tidak menambah pekerjaan lain.
3. Menulis kode dengan gaya yang sama seperti repo (ikuti file yang ada), tanpa dependensi baru, tanpa refactor di luar lingkup.
4. Menjalankan test + verifikasi, lalu membuka PR dengan label **`grokbot-authored`**.
5. Menulis di PR: apa yang dikerjakan, bukti, dan bagian mana yang paling ia ragukan (untuk membantu review Claude).
6. Memperbarui `HANDOFF.md`: item selesai, item tersisa.

Yang **tidak boleh** dilakukan Grok Bot saat mode cadangan:
- Merge PR-nya sendiri.
- Menyentuh area yang dilarang di `HANDOFF.md`.
- Menambah dependensi, mengubah CI, arsitektur, skema database, auth.
- Mengerjakan hal di luar daftar.
- Mengklaim selesai tanpa bukti.

## Saat kuota Claude Code aktif kembali (WAJIB)
**Langkah pertama Claude Code, sebelum pekerjaan lain:**
1. Baca `HANDOFF.md` (versi Grok Bot).
2. Daftar semua PR/commit berlabel `grokbot-authored` sejak handoff.
3. Review setiap satu:
   - baca diff;
   - jalankan ulang test dan verifikasi;
   - cek apakah ada helper/dependensi baru yang tidak perlu;
   - cek apakah ada perubahan di luar lingkup `HANDOFF.md`;
   - cek bukti live (screenshot/log).
4. Keluarkan verdict untuk masing-masing: `PASS`, `ISSUES`, atau `BLOCKED` (format di `templates/verdict.md`).
5. `ISSUES` → Claude memperbaiki atau meminta Grok Bot memperbaiki (jika kuota masih ada); `BLOCKED` → kembalikan ke operator.
6. Baru setelah semua direview, Claude Code melanjutkan pekerjaan barunya.

**Aturan keras:** tidak ada PR `grokbot-authored` yang di-merge sebelum Claude Code memberi `PASS`. Branch protection/CI dapat menegakkan ini lewat required check bernama `claude-review`.

## Ringkasan siklus
```
Claude aktif → kerja → HANDOFF.md → kuota habis
   → Grok Bot ambil item terbatas → PR label grokbot-authored
   → kuota Claude aktif → Claude review SEMUA pekerjaan Grok Bot dulu → verdict
   → PASS → merge (atau operator untuk risiko tinggi) → lanjut kerja baru
```
