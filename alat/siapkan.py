"""Periksa semua gambar di pose/, setengah-badan/, dan chibi/, buat versi siap pakainya, lalu perbarui galeri/ dan tabelnya di README.

    python3 alat/siapkan.py            kerjakan
    python3 alat/siapkan.py --periksa  hanya memeriksa, gagal kalau ada yang salah atau belum disiapkan

Butuh Pillow. Gambar aslinya tidak pernah diubah.
"""
import hashlib, json, re, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

AKAR = Path(__file__).resolve().parent.parent
SIAP, CATATAN, README = AKAR / 'siap-pakai', AKAR / 'siap-pakai' / 'sumber.json', AKAR / 'README.md'
LEMBAR = AKAR / 'galeri'
JENIS = {'pose': ('Pose', 'Seluruh badan'), 'setengah-badan': ('Setengah badan', 'Ekspresi dan gerakan tangan'), 'chibi': ('Chibi', 'Versi mungil')}
UTAMA = ['kedip', 'melayang', 'peace', 'sambut']
TINGGI = 1000   # tinggi versi siap pakai; gambar yang lebih kecil tidak diperbesar
MINIMAL = 800   # tinggi badan terkecil yang diterima
SAMAR = 8       # titik setransparan ini (dari 255) tidak terlihat, jadi tidak dihitung sebagai bagian gambar


def periksa(f):
    """Alasan gambar ini ditolak, atau None."""
    if not all(re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', x) for x in (f.parent.name, f.stem)):
        return 'nama folder dan berkas hanya boleh huruf kecil, angka, dan tanda hubung'
    im = Image.open(f)
    if im.mode != 'RGBA':
        return 'latarnya harus transparan (PNG RGBA)'
    k = kotak(im)
    if k is None or im.getchannel('A').resize((1, 1), Image.BOX).getpixel((0, 0)) > 250:
        return 'gambarnya kosong atau latarnya belum dihapus'
    if k[3] - k[1] < MINIMAL:
        return f'badannya hanya {k[3] - k[1]} piksel, minimal {MINIMAL}'


def kotak(im):
    return im.getchannel('A').point(lambda a: 255 if a > SAMAR else 0).getbbox()


def siapkan(f, ke):
    im = Image.open(f); im = im.crop(kotak(im)); im.putalpha(im.getchannel('A').point(lambda a: a if a > SAMAR else 0))
    ke.parent.mkdir(parents=True, exist_ok=True)
    im.thumbnail((im.width, TINGGI), Image.LANCZOS)
    im.save(ke, quality=88, method=6)


def berkas(jenis, folder):
    """Nama gambar di satu folder kostum, pose utamanya lebih dulu."""
    return sorted((f.stem for f in (AKAR / jenis / folder).glob('*.png')), key=lambda s: (UTAMA.index(s) if s in UTAMA else 99, s))


def lembar(jenis, acara):
    """Semua gambar sejenis dalam satu lembar kecil, dengan nama berkasnya. Satu gambar jauh lebih ringan dibuka daripada puluhan."""
    lebar, tinggi, kolom = (250, 290, 4) if jenis == 'pose' else (230, 230, 5); huruf, judul = ImageFont.load_default(17), ImageFont.load_default(26)
    isi = [(a['folder'], l) for a in acara if (l := berkas(jenis, a['folder']))]
    im = Image.new('RGB', (kolom * lebar, sum(56 + -(-len(l) // kolom) * (tinggi + 44) for _, l in isi)), '#fffdf4'); d = ImageDraw.Draw(im); y = 0
    for folder, l in isi:
        d.text((20, y + 16), folder, '#1d0b02', judul); y += 56
        for n, s in enumerate(l):
            x, b = n % kolom * lebar, y + n // kolom * (tinggi + 44); k = Image.open(SIAP / jenis / folder / f'{s}.webp').convert('RGBA'); k.thumbnail((lebar - 20, tinggi), Image.LANCZOS)
            im.paste(k, (x + (lebar - k.width) // 2, b + tinggi - k.height), k); d.text((x + lebar / 2, b + tinggi + 20), s, '#1d0b02', huruf, 'mm')
        y += -(-len(l) // kolom) * (tinggi + 44)
    LEMBAR.mkdir(exist_ok=True); im.save(LEMBAR / f'{jenis}.webp', quality=80, method=6)


def daftar(acara):
    """Tabel di README: jumlah gambar tiap jenis dan tautannya."""
    baris = ['| Jenis | Isi | Lihat semua |', '| --- | --- | --- |']
    for jenis, (judul, ket) in JENIS.items():
        l = [n for a in acara if (n := len(berkas(jenis, a['folder'])))]
        if l: baris.append(f'| [{judul}]({jenis}/) | {ket}. {sum(l)} gambar, {len(l)} kostum | [galeri/{jenis}.webp](galeri/{jenis}.webp) |')
    return '\n'.join(baris)


def main():
    hanya = '--periksa' in sys.argv; acara = json.loads((AKAR / 'acara.json').read_text())['acara']; salah = []; baru = {}; kerja = []
    lama = json.loads(CATATAN.read_text()) if CATATAN.exists() else {}
    for f in sorted(p for j in JENIS for p in (AKAR / j).rglob('*') if p.is_file()):
        nama = f.relative_to(AKAR).as_posix()
        if f.suffix != '.png' or nama.count('/') != 2:
            salah.append(f'{nama}: harus <jenis>/<kostum>/<nama>.png'); continue
        if f.parent.name not in {a['folder'] for a in acara}:
            salah.append(f'{nama}: kostum "{f.parent.name}" belum ada di acara.json'); continue
        if s := periksa(f):
            salah.append(f'{nama}: {s}'); continue
        baru[nama] = hashlib.sha256(f.read_bytes()).hexdigest(); ke = SIAP / nama.replace('.png', '.webp')
        if lama.get(nama) != baru[nama] or not ke.exists():
            if hanya: salah.append(f'{nama}: versi siap pakainya belum dibuat')
            else: kerja.append((f, ke))
    if salah:
        sys.exit('\n'.join(['Ada yang perlu dibetulkan:'] + salah))
    if kerja:
        with ProcessPoolExecutor() as p: list(p.map(siapkan, *zip(*kerja)))
        print('dibuat', *(ke.relative_to(AKAR) for _, ke in kerja), sep='\n  ')
    sisa = [f for f in SIAP.rglob('*.webp') if f.relative_to(SIAP).as_posix().replace('.webp', '.png') not in baru]
    t = README.read_text(); isi = re.sub(r'(<!-- galeri -->\n).*(<!-- /galeri -->)', lambda m: m[1] + daftar(acara) + '\n' + m[2], t, flags=re.S)
    kurang = [j for j in JENIS if (kerja or sisa or not (LEMBAR / f'{j}.webp').exists()) and any(n.startswith(j + '/') for n in baru)]
    if hanya:
        if sisa or kurang or isi != t: sys.exit('Jalankan python3 alat/siapkan.py lalu commit hasilnya.')
    else:
        for f in sisa: f.unlink(); print('dihapus', f.relative_to(AKAR))
        for j in kurang: lembar(j, acara)
        CATATAN.parent.mkdir(exist_ok=True); CATATAN.write_text(json.dumps(baru, indent=1) + '\n'); README.write_text(isi)
    print(f'{len(baru)} gambar beres')


if __name__ == '__main__':
    main()
