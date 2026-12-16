# Aset karakter stikman-cerita

Koleksi tokoh video (pose animasi berlatar transparan) untuk skill Claude **stikman-cerita** tema tambang.
Skill hanya mengunduh pose yang dipakai naskah, jadi repo ini boleh berisi banyak tokoh dan gaya.

## Isi

| Folder | Isi |
| --- | --- |
| `karakter/<tokoh>/meta.json` | nama, tinggi tokoh, pose bawaan, gaya |
| `karakter/<tokoh>/<pose>/sheet.webp` | semua frame pose dalam satu lembar |
| `karakter/<tokoh>/<pose>/info.json` | fps, jumlah frame, berulang atau sekali main |
| `katalog.json` | daftar tokoh + pose + sha256 (dibaca skill) |

## Menambah tokoh atau pose

1. Buat video pose 8 detik berlatar magenta (lihat dokumen "Katalog konten tambang", tab Prompt gambar & Veo 3).
2. Kirim ke Claude di chat; Claude memproses video jadi `sheet.webp` + `info.json`.
3. Jalankan `python3 perbarui_katalog.py` lalu commit. Tanpa langkah ini skill tidak melihat pose baru.

Semua isi repo ini publik.
