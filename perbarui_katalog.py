# -*- coding: utf-8 -*-
"""Tulis ulang katalog.json dari isi folder karakter/ (jalankan setiap kali menambah tokoh atau pose).
katalog.json dibaca skill stikman-cerita (ambil_karakter.py) untuk tahu tokoh, pose, ukuran, dan sha256 tiap file."""
import os, json, hashlib

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

kat = {"versi": 1, "karakter": {}}
for nama in sorted(os.listdir("karakter")):
    d = os.path.join("karakter", nama)
    if not os.path.isfile(os.path.join(d, "meta.json")):
        continue
    meta = json.load(open(os.path.join(d, "meta.json")))
    pose = {}
    for p in sorted(os.listdir(d)):
        pd = os.path.join(d, p)
        if os.path.isfile(os.path.join(pd, "info.json")) and os.path.isfile(os.path.join(pd, "sheet.webp")):
            info = json.load(open(os.path.join(pd, "info.json")))
            pose[p] = {"info.json": sha(os.path.join(pd, "info.json")), "sheet.webp": sha(os.path.join(pd, "sheet.webp")),
                       "ukuran": os.path.getsize(os.path.join(pd, "sheet.webp")), "frame": info.get("n"), "loop": info.get("loop", True)}
    kat["karakter"][nama] = {"nama": meta.get("nama", nama), "gaya": meta.get("gaya", "semi-2d"), "bawaan": meta.get("bawaan", "diam"), "pose": pose}
json.dump(kat, open("katalog.json", "w"), indent=1, ensure_ascii=False)
print("katalog.json:", {k: len(v["pose"]) for k, v in kat["karakter"].items()})
