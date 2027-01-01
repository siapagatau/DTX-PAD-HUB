#!/usr/bin/env python3
"""Bungkus folder kit jadi file .kitdtxkdg (zip) dan periksa isinya.

Pemakaian:
    python tools/pack_kit.py "tools/sumber-kit/Contoh Kit 4 Pad"            -> kit/Contoh Kit 4 Pad.kitdtxkdg
    python tools/pack_kit.py "folder-kit" -o "kit/Nama Bebas.kitdtxkdg"

Folder kit harus berisi kit.json, folder images/ dan folder sounds/ (lihat docs/FORMAT-KIT.md).
Cara termudah membuat kit: buat di aplikasi, EXPORT, lalu upload hasilnya langsung ke folder kit/.
Script ini berguna kalau kamu menyusun kit dari folder (mis. diedit di komputer).
"""
import argparse, json, os, sys, zipfile

EXT = ".kitdtxkdg"
MAX_PADS = 128

def validate(folder):
    errors, warnings = [], []
    manifest = os.path.join(folder, "kit.json")
    if not os.path.isfile(manifest):
        return ["kit.json tidak ditemukan"], warnings
    try:
        with open(manifest, encoding="utf-8") as f:
            kit = json.load(f)
    except Exception as e:
        return [f"kit.json bukan JSON valid: {e}"], warnings
    if kit.get("format") != "dtx-kit":
        warnings.append('field "format" sebaiknya "dtx-kit"')
    pads = kit.get("pads", [])
    if not isinstance(pads, list) or not pads:
        warnings.append("kit tidak punya pad")
        pads = []
    if len(pads) > MAX_PADS:
        errors.append(f"pad terlalu banyak ({len(pads)} > {MAX_PADS})")
    seen = set()
    for p in pads:
        pid = p.get("id")
        if not isinstance(pid, int) or not 1 <= pid <= MAX_PADS:
            errors.append(f"id pad tidak valid: {pid!r}")
            continue
        if pid in seen:
            errors.append(f"id pad ganda: {pid}")
        seen.add(pid)
        img, snd = p.get("image"), p.get("sound")
        if img and not os.path.isfile(os.path.join(folder, "images", img)):
            errors.append(f"pad {pid}: gambar tidak ada: images/{img}")
        if snd and not os.path.isfile(os.path.join(folder, "sounds", snd)):
            errors.append(f"pad {pid}: suara tidak ada: sounds/{snd}")
        if not snd:
            warnings.append(f"pad {pid}: belum ada suara")
    bg = kit.get("background")
    if bg and not os.path.isfile(os.path.join(folder, "images", bg)):
        errors.append(f"latar tidak ada: images/{bg}")
    return errors, warnings

def pack(folder, out):
    errors, warnings = validate(folder)
    for w in warnings:
        print("peringatan:", w)
    if errors:
        for e in errors:
            print("ERROR:", e)
        sys.exit(1)
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for root, _, files in os.walk(folder):
            for name in sorted(files):
                full = os.path.join(root, name)
                z.write(full, os.path.relpath(full, folder).replace(os.sep, "/"))
    print(f"OK -> {out} ({os.path.getsize(out) / 1024:.0f} KB)")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder")
    ap.add_argument("-o", "--output")
    a = ap.parse_args()
    folder = a.folder.rstrip("/\\")
    pack(folder, a.output or os.path.join("kit", os.path.basename(folder) + EXT))
