"""Periksa semua gambar di pose/, buat versi siap pakainya, dan perbarui galeri di README.

    python3 alat/siapkan.py            kerjakan
    python3 alat/siapkan.py --periksa  hanya memeriksa, gagal kalau ada yang salah atau belum disiapkan

Butuh Pillow. Gambar di pose/ tidak pernah diubah.
"""
import hashlib, json, re, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from PIL import Image

AKAR = Path(__file__).resolve().parent.parent
POSE, SIAP, CATATAN, README = AKAR / 'pose', AKAR / 'siap-pakai', AKAR / 'siap-pakai' / 'sumber.json', AKAR / 'README.md'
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


def galeri(acara):
    baris = []
    for a in acara:
        l = sorted((POSE / a['folder']).glob('*.png'), key=lambda f: (UTAMA.index(f.stem) if f.stem in UTAMA else 99, f.stem))
        if l:
            baris += [f"### {a['nama']}", '', ' '.join(f'<a href="pose/{a["folder"]}/{f.name}"><img src="siap-pakai/{a["folder"]}/{f.stem}.webp" height="240" alt="Ayumu, pose {f.stem}"></a>' for f in l), '']
    belum = [f"{a['nama']} (`{a['folder']}`)" for a in acara if not any((POSE / a['folder']).glob('*.png'))]
    return '\n'.join(baris + ([f"Belum ada gambarnya: {', '.join(belum)}."] if belum else []))


def main():
    hanya = '--periksa' in sys.argv; acara = json.loads((AKAR / 'acara.json').read_text())['acara']; salah = []; baru = {}; kerja = []
    lama = json.loads(CATATAN.read_text()) if CATATAN.exists() else {}
    for f in sorted(p for p in POSE.rglob('*') if p.is_file()):
        nama = f.relative_to(POSE).as_posix()
        if f.suffix != '.png' or nama.count('/') != 1:
            salah.append(f'{nama}: harus pose/<kostum>/<pose>.png'); continue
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
    t = README.read_text(); isi = re.sub(r'(<!-- galeri -->\n).*(<!-- /galeri -->)', lambda m: m[1] + galeri(acara) + '\n' + m[2], t, flags=re.S)
    if hanya:
        if sisa or isi != t: sys.exit('Jalankan python3 alat/siapkan.py lalu commit hasilnya.')
    else:
        for f in sisa: f.unlink(); print('dihapus', f.relative_to(AKAR))
        CATATAN.parent.mkdir(exist_ok=True); CATATAN.write_text(json.dumps(baru, indent=1) + '\n'); README.write_text(isi)
    print(f'{len(baru)} gambar beres')


if __name__ == '__main__':
    main()
