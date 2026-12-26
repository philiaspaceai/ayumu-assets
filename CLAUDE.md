# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

Aset gambar Ayumu (歩夢), maskot Philia Space. Teks di repo ini berbahasa Indonesia. Susunan, syarat gambar, dan cara menambahnya ada di README.md.

```bash
pip install pillow
python3 alat/siapkan.py             # buat siap-pakai/, galeri/, dan tabel README
python3 alat/siapkan.py --periksa   # periksa saja
```

- Gambar tersusun `<jenis>/<kostum>/<nama>.png`. Jenisnya (`pose`, `setengah-badan`, `chibi`) ada di `JENIS` dalam `siapkan.py`, dan kostumnya di `acara.json`. Jenis baru juga harus ditambahkan ke `paths` di `siapkan.yml`.
- Kiriman pemilik repo biasanya zip dengan nama seperti `ayumu-chibi-06-lompat-gembira.png`. Buang awalan dan nomornya, kompres dengan `oxipng`, lalu pastikan pikselnya sama dengan aslinya.
- Tiap push yang mengubah gambar atau `acara.json` menjalankan `siapkan.yml`, yang meng-commit hasilnya sendiri. Tarik dulu (`git pull`) sebelum mengerjakan perubahan berikutnya.
- Gambar di luar `siap-pakai/` adalah aslinya. Jangan diperkecil, dipotong, atau disimpan ulang dengan mutu lebih rendah. Mengompresnya boleh kalau pikselnya tetap sama persis (`oxipng`).
- `siap-pakai/`, `galeri/`, dan tabel galeri di README ditulis oleh `siapkan.py`. Jangan diubah tangan.
- README cukup memuat satu gambar supaya halamannya cepat dibuka. Gambar lain dilihat lewat `galeri/`.
- Tiap proyek Philia Space berdiri sendiri. Aplikasi menyalin gambar yang dibutuhkan ke reponya, bukan mengambilnya dari sini saat dibangun atau dijalankan. Mengganti gambar di sini tidak mengubah aplikasi mana pun.
- Repo ini publik. Hapus metadata foto (EXIF) sebelum commit, dan jangan menaruh bahan yang belum boleh dilihat orang.
- Gambar berlisensi CC BY-NC-ND 4.0 ditambah izin fan art, kodenya MIT. Kalau LICENSE.md diubah, samakan ringkasannya di README. Izin CC yang sudah diberikan tidak bisa ditarik kembali.
