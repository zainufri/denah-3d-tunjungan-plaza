# Denah 3D Tunjungan Plaza

Karya pribadi Zainufri Aziz. Bukan peta resmi Tunjungan Plaza.

## Publikasi
1. Buat repository **Public** di GitHub, misalnya `denah-tp`.
2. Add file > Upload files, unggah `index.html`, `tenants.csv`, dan `README.md`, lalu Commit.
3. Settings > Pages > Source: **Deploy from a branch**, Branch: **main**, folder **/(root)**, Save.
4. Tunggu beberapa menit. Alamatnya: `https://USERNAME.github.io/denah-tp/`

## Update tenant
Edit `tenants.csv` (ikon pensil di GitHub), lalu Commit.

| Kolom | Isi |
|---|---|
| nama | Nama tenant |
| tp | Angka 1 sampai 6 |
| lantai | LG, UG, 1, 2, ... Lebih dari satu dipisah `\|` |
| telepon | Boleh kosong |
| kategori | Harus sama dengan kategori di web, selain itu masuk "Lainnya" |
| keterangan | Boleh kosong |

## Update otomatis
1. Unggah juga `scripts/update_tenant.py`.
2. Add file > Create new file, beri nama `.github/workflows/update-tenant.yml`, tempel isinya, Commit.
3. Tab Actions > Update tenant > Run workflow, lalu periksa log-nya.

Setelah itu berjalan tiap Senin pukul 03.00 WIB (jadwal GitHub bisa terlambat).
Nama, TP, lantai, dan telepon mengikuti situs resmi. Kategori dan keterangan lama dipertahankan.
Baris dengan kolom `sumber` selain `resmi` dianggap manual dan tidak dihapus.

## Catatan
Kalau sumber data gagal dimuat, web memakai data bawaan di dalam `index.html`.
