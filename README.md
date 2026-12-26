# Aset Ayumu

Gambar resmi Ayumu (歩夢・あゆむ), maskot komunitas belajar bahasa Jepang [愛間 Philia Space](https://philiaspace.my.id/). Dipakai di [PhiLook](https://github.com/philiaspaceai/philook), [kamusjepang.id](https://kamusjepang.id), dan karya Philia Space lainnya.

<a href="referensi/lembar-karakter.pdf"><img src="referensi/lembar-karakter.webp" alt="Lembar karakter Ayumu dari depan, belakang, dan samping"></a>

## Mau pakai yang mana?

| Untuk | Ambil dari |
| --- | --- |
| Web, aplikasi, Discord | `siap-pakai/`: WebP transparan, tinggi 1000 piksel, pinggirnya sudah dipotong |
| Cetak, poster, atau diedit lagi | `pose/`: PNG transparan ukuran penuh |
| Menggambar Ayumu | `referensi/`: lembar karakter dan tampilan tiga sisi |

## Galeri

Sentuh gambarnya untuk membuka ukuran penuh.

<!-- galeri -->
### Seragam biasa

<a href="pose/dasar/kedip.png"><img src="siap-pakai/dasar/kedip.webp" height="240" alt="Ayumu, pose kedip"></a> <a href="pose/dasar/melayang.png"><img src="siap-pakai/dasar/melayang.webp" height="240" alt="Ayumu, pose melayang"></a> <a href="pose/dasar/peace.png"><img src="siap-pakai/dasar/peace.webp" height="240" alt="Ayumu, pose peace"></a> <a href="pose/dasar/sambut.png"><img src="siap-pakai/dasar/sambut.webp" height="240" alt="Ayumu, pose sambut"></a>

### Natal (クリスマス)

<a href="pose/natal/kedip.png"><img src="siap-pakai/natal/kedip.webp" height="240" alt="Ayumu, pose kedip"></a> <a href="pose/natal/melayang.png"><img src="siap-pakai/natal/melayang.webp" height="240" alt="Ayumu, pose melayang"></a> <a href="pose/natal/peace.png"><img src="siap-pakai/natal/peace.webp" height="240" alt="Ayumu, pose peace"></a> <a href="pose/natal/sambut.png"><img src="siap-pakai/natal/sambut.webp" height="240" alt="Ayumu, pose sambut"></a>

Belum ada gambarnya: Tahun Baru (お正月) (`tahun-baru`), Setsubun (節分) (`setsubun`), Hinamatsuri (ひな祭り) (`hinamatsuri`), Musim sakura (お花見) (`sakura`), Tanabata (七夕) (`tanabata`), Festival musim panas (夏祭り) (`musim-panas`), Tsukimi (お月見) (`tsukimi`), Halloween (ハロウィン) (`halloween`).
<!-- /galeri -->

## Susunan

```
pose/<kostum>/<pose>.png         gambar asli
siap-pakai/<kostum>/<pose>.webp  dibuat otomatis dari pose/, jangan diubah sendiri
referensi/                       lembar karakter, tampak depan, samping, dan belakang
panduan/                         brief kostum tiap acara
acara.json                       daftar kostum dan tanggal tampilnya
alat/siapkan.py                  memeriksa gambar dan membuat versi siap pakai
```

Jenis aset lain nanti mendapat folder sendiri di tingkat paling atas: `stiker/` untuk stiker dan emoji, `ilustrasi/` untuk gambar berlatar.

## Menambah gambar

1. Taruh PNG-nya di `pose/<kostum>/<pose>.png`. Nama folder kostum diambil dari `acara.json`.
2. Selesai. GitHub memeriksa gambarnya, membuat versi siap pakai, dan memperbarui galeri di atas.

Syaratnya: latar transparan, tinggi badan minimal 1000 piksel, nama berkas huruf kecil tanpa spasi. Kostum baru didaftarkan dulu di `acara.json`.

Empat pose utama selalu ada di tiap kostum: `kedip`, `melayang`, `peace`, dan `sambut`. Aplikasi menukar kostum hanya dengan mengganti foldernya, jadi posisi kepala dan tangannya perlu semirip mungkin dengan `dasar`. Di pose `sambut`, tangan yang terangkat harus kosong karena PhiLook menaruh lensanya di situ. Selengkapnya ada di [brief acara](panduan/brief-acara.pdf).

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
