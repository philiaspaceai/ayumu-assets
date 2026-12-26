# Aset Ayumu

Gambar resmi Ayumu (歩夢・あゆむ), maskot komunitas belajar bahasa Jepang [愛間 Philia Space](https://philiaspace.my.id/). Dipakai di [PhiLook](https://github.com/philiaspaceai/philook), [kamusjepang.id](https://kamusjepang.id), dan karya Philia Space lainnya.

<a href="referensi/lembar-karakter.pdf"><img src="referensi/lembar-karakter.webp" alt="Lembar karakter Ayumu dari depan, belakang, dan samping"></a>

## Mau pakai yang mana?

| Untuk | Ambil dari |
| --- | --- |
| Web, aplikasi, Discord | `siap-pakai/`: WebP transparan, tinggi paling banyak 1000 piksel, pinggirnya sudah dipotong |
| Cetak, poster, atau diedit lagi | `pose/`, `setengah-badan/`, `chibi/`: PNG transparan ukuran penuh |
| Menggambar Ayumu | `referensi/`: lembar karakter dan tampilan tiga sisi |

## Galeri

**Pose** untuk situs dan aplikasi, berganti kostum tiap acara. **Setengah badan** dan **chibi** untuk pengumuman, poster, dan stiker.

<!-- galeri -->
| Jenis | Isi | Lihat semua |
| --- | --- | --- |
| [Pose](pose/) | Seluruh badan. 40 gambar, 10 kostum | [galeri/pose.webp](galeri/pose.webp) |
| [Setengah badan](setengah-badan/) | Ekspresi dan gerakan tangan. 20 gambar, 1 kostum | [galeri/setengah-badan.webp](galeri/setengah-badan.webp) |
| [Chibi](chibi/) | Versi mungil. 20 gambar, 1 kostum | [galeri/chibi.webp](galeri/chibi.webp) |
<!-- /galeri -->

## Susunan

```
pose/<kostum>/<nama>.png            seluruh badan, empat pose tiap kostum
setengah-badan/<kostum>/<nama>.png  ekspresi dan gerakan, sampai pinggang atau rok
chibi/<kostum>/<nama>.png           versi mungil
galeri/<jenis>.webp                 semua gambar sejenis dalam satu lembar, dibuat otomatis
siap-pakai/<jenis>/<kostum>/        versi ringan, dibuat otomatis, jangan diubah sendiri
referensi/                          lembar karakter, tampak depan, samping, dan belakang
panduan/                            brief kostum tiap acara
acara.json                          daftar kostum dan tanggal tampilnya
alat/siapkan.py                     memeriksa gambar dan membuat versi siap pakai
```

Jenis aset lain nanti mendapat folder sendiri di tingkat paling atas, misalnya `ilustrasi/` untuk gambar berlatar. Kalau bentuknya sama (PNG transparan per kostum), cukup daftarkan di `JENIS` dalam `alat/siapkan.py`.

## Menambah gambar

1. Taruh PNG-nya di folder jenis dan kostumnya, misalnya `chibi/natal/lompat-gembira.png`. Nama folder kostum diambil dari `acara.json`; `dasar` untuk seragam biasa.
2. Selesai. GitHub memeriksa gambarnya, membuat versi siap pakai, dan memperbarui galerinya.

Syaratnya: latar transparan, tinggi badan minimal 800 piksel, nama berkas huruf kecil tanpa spasi. Kostum baru didaftarkan dulu di `acara.json`.

Khusus `pose/`, empat pose utama selalu ada di tiap kostum: `kedip`, `melayang`, `peace`, dan `sambut`. Aplikasi menukar kostum hanya dengan mengganti foldernya, jadi posisi kepala dan tangannya perlu semirip mungkin dengan `dasar`. Di pose `sambut`, tangan yang terangkat harus kosong karena PhiLook menaruh lensanya di situ. Selengkapnya ada di [brief acara](panduan/brief-acara.pdf).

## Warna

| | Bagian | Kode |
| --- | --- | --- |
| 🟦 | Cape | `#40546a` |
| 🟩 | Tepi cape | `#b2dbc9` |
| 🟨 | Pita dan kancing | `#f0ef8b` |
| 🟫 | Legging | `#574b3c` |
| 🟧 | Rambut | `#d0b894` |
| ⬛ | Sepatu dan kacamata | `#34373b` |

Ini warna datar dari lembar karakter. Di gambar yang diarsir, warnanya bisa sedikit lebih gelap atau terang.

## Lisensi

Gambar Ayumu © Philia Space, [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.id): boleh dibagikan dengan menyebut Philia Space, tidak untuk komersial, dan tidak dalam bentuk yang diubah. Fan art yang sopan dan nonkomersial juga boleh.

Desain karakter dan warna dasarnya digambar tangan, sedangkan arsiran, pose lain, dan kostum acara dibuat dengan bantuan AI. Selengkapnya di [LICENSE.md](LICENSE.md).
