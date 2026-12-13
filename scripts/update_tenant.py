"""Tarik daftar Shop & Dine dari tunjunganplaza.com lalu perbarui tenants.csv."""
import csv, html, http.cookiejar, re, sys, time, urllib.parse, urllib.request

BASE = "https://tunjunganplaza.com"
FILE = "tenants.csv"
KOLOM = ["nama", "tp", "lantai", "telepon", "kategori", "keterangan", "sumber"]
# id kategori di situs -> kategori di denah (dipakai hanya untuk tenant baru)
KATEGORI = {"5": "Tas, jam & perhiasan", "10": "Hiburan & foto", "11": "Fashion",
    "12": "Kecantikan & perawatan", "13": "Rumah & gaya hidup", "14": "Elektronik & gadget",
    "15": "Hiburan & foto", "16": "Bank & ATM", "17": "Lainnya", "18": "Kesehatan & optik",
    "19": "Lainnya", "21": "Sepatu & olahraga", "22": "Sepatu & olahraga", "23": "Layanan",
    "24": "Kesehatan & optik", "25": "Anchor & bioskop", "26": "Anak & mainan",
    "27": "Tas, jam & perhiasan"}

web = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))

def ambil(bagian, halaman, kategori=""):
    data = urllib.parse.urlencode({"alphabet": "", "category": kategori, "floor": "",
                                   "brand": "", "paging": halaman}).encode()
    req = urllib.request.Request(f"{BASE}/{bagian}/load_data", data=data, headers={
        "User-Agent": "denah-tp-updater (proyek pribadi)",
        "X-Requested-With": "XMLHttpRequest", "Referer": f"{BASE}/{bagian}"})
    time.sleep(1)
    with web.open(req, timeout=60) as r:
        return r.read().decode("utf-8", "replace")

def bersih(x):
    return " ".join(html.unescape(re.sub(r"<[^>]*>", " ", x)).split())

def baca_kartu(isi):
    hasil = []
    for blok in isi.split("title-thumbnail-image-content-shopping-mall")[1:]:
        nama = re.search(r"<a\b[^>]*>(.*?)</a>", blok, re.S)
        lok = re.search(r"glyphicon-map-marker.*?</span>(.*?)</div>", blok, re.S)
        tel = re.search(r"glyphicon-earphone.*?</span>(.*?)</div>", blok, re.S)
        if not nama:
            continue
        lokasi = bersih(lok.group(1)) if lok else ""
        tp = re.search(r"TP\s*([1-6])", lokasi)
        lantai = re.findall(r"\b(LG|UG|10|[1-9])\b", lokasi.split("Level", 1)[1]) if "Level" in lokasi else []
        telepon = bersih(tel.group(1)) if tel else ""
        hasil.append({"nama": bersih(nama.group(1)), "tp": tp.group(1) if tp else "",
                      "lantai": "|".join(lantai), "telepon": "" if telepon == "-" else telepon})
    return hasil

def semua(bagian, kategori=""):
    isi = ambil(bagian, 1, kategori)
    total = re.search(r'id="temppaging"[^>]*value="(\d+)"', isi)
    total = int(total.group(1)) if total else 0
    hasil = baca_kartu(isi)
    for h in range(2, (total + 19) // 20 + 1):
        hasil += baca_kartu(ambil(bagian, h, kategori))
    return hasil, total

def kunci(nama):
    return re.sub(r"[\W_]", "", nama.lower())

def gabung(lama, resmi, kategori_baru):
    per_nama = {}
    for r in lama:
        per_nama.setdefault(kunci(r["nama"]), []).append(r)
    hasil, sudah = [], set()
    for x in resmi:
        k = kunci(x["nama"])
        calon = per_nama.get(k, [])
        cocok = next((c for c in calon if c["tp"] == x["tp"]), calon[0] if calon else {})
        baris = {"nama": cocok.get("nama") or x["nama"],
                 "tp": x["tp"] or cocok.get("tp", ""),
                 "lantai": x["lantai"] or cocok.get("lantai", ""),
                 "telepon": x["telepon"] or cocok.get("telepon", ""),
                 "kategori": cocok.get("kategori") or kategori_baru(k, x["bagian"]),
                 "keterangan": cocok.get("keterangan", ""), "sumber": "resmi"}
        tanda = (k, baris["tp"], baris["lantai"])
        if baris["tp"] and baris["lantai"] and tanda not in sudah:
            sudah.add(tanda)
            hasil.append(baris)
    nama_resmi = {kunci(x["nama"]) for x in resmi}
    # baris manual (tidak pernah ada di situs resmi) dipertahankan
    hasil += [r for r in lama if r.get("sumber") != "resmi" and kunci(r["nama"]) not in nama_resmi]
    return sorted(hasil, key=lambda r: r["nama"].lower())

def main():
    with open(FILE, encoding="utf-8-sig", newline="") as f:
        lama = list(csv.DictReader(f))
    resmi = []
    for bagian in ("shop", "dine"):
        data, total = semua(bagian)
        print(f"{bagian}: terbaca {len(data)} dari {total}")
        if not total or len(data) < total * 0.9:
            sys.exit(f"Data {bagian} tidak lengkap, tenants.csv tidak diubah.")
        resmi += [dict(x, bagian=bagian) for x in data]
    jumlah_lama = sum(r.get("sumber") == "resmi" for r in lama)
    if len(resmi) < jumlah_lama * 0.8:
        sys.exit("Jumlah tenant anjlok, tenants.csv tidak diubah.")

    kenal = {kunci(r["nama"]) for r in lama}
    peta = {}
    if any(x["bagian"] == "shop" and kunci(x["nama"]) not in kenal for x in resmi):
        for kode, nama_kat in KATEGORI.items():
            for x in semua("shop", kode)[0]:
                peta.setdefault(kunci(x["nama"]), nama_kat)

    hasil = gabung(lama, resmi, lambda k, bagian: "Restoran" if bagian == "dine" else peta.get(k, "Lainnya"))
    with open(FILE, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, KOLOM, extrasaction="ignore", restval="")
        w.writeheader()
        w.writerows(hasil)
    baru = sorted({x["nama"] for x in resmi if kunci(x["nama"]) not in kenal})
    manual = sum(r.get("sumber") != "resmi" for r in hasil)
    print(f"Total {len(hasil)} baris, {manual} manual. Tenant baru: {', '.join(baru) or '-'}")

if __name__ == "__main__":
    main()
