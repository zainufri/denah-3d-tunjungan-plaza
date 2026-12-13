# Denah 3D Tunjungan Plaza

Denah 3D interaktif Tunjungan Plaza Surabaya (TP 1–6), lengkap dengan direktori tenant.

**[Buka denahnya](https://zainufri.github.io/denah-3d-tunjungan-plaza/)**

> Proyek pribadi Zainufri Aziz. Bukan peta resmi dan tidak berafiliasi dengan Tunjungan Plaza atau Pakuwon Group.

## Fitur
- Denah bertumpuk lantai LG, UG, dan 1 sampai 5
- Pencarian tenant dengan filter kategori, lantai, dan gedung
- Penanda eskalator, tangga, lift, dan toilet
- Info parkir dan akses masuk
- Tampak atas dan mode satelit
- Bisa dibuka di HP maupun komputer

## Cara pakai
| Aksi | Komputer | HP |
|---|---|---|
| Putar | Geser mouse | Geser satu jari |
| Zoom | Scroll | Cubit |
| Pindah posisi | Shift + geser, atau klik kanan + geser | Geser dua jari |

Saat tenant dipilih, yang disorot adalah area gedungnya, bukan posisi toko.

## Data tenant
Daftar tenant disimpan di `tenants.csv`. GitHub Actions dijadwalkan mengambil data dari halaman
[Shop](https://tunjunganplaza.com/shop) dan [Dine](https://tunjunganplaza.com/dine) tiap Senin pukul 03.00 WIB
(jadwal GitHub bisa terlambat). Data bisa saja belum sesuai kondisi di lapangan.

Untuk menjalankan manual: tab **Actions → Update tenant → Run workflow**.

### Mengedit manual
| Kolom | Isi |
|---|---|
| `nama` | Nama tenant |
| `tp` | Angka 1 sampai 6 |
| `lantai` | LG, UG, 1, 2, dan seterusnya. Lebih dari satu dipisah `\|` |
| `telepon` | Boleh kosong |
| `kategori` | Sama dengan kategori di web. Selain itu masuk "Lainnya" |
| `keterangan` | Boleh kosong |
| `sumber` | `resmi` untuk data dari situs TP. Kosongkan untuk tambahan manual |

Pada baris `resmi`, nama lama, kategori, dan keterangan dipertahankan, sedangkan TP, lantai, dan telepon mengikuti situs resmi.
Baris manual tidak dihapus selama nama tenantnya tidak muncul di situs resmi.

## Struktur
```
index.html                           halaman denah
tenants.csv                          daftar tenant
scripts/update_tenant.py             pengambil data
.github/workflows/update-tenant.yml  jadwal update
```

## Lisensi
Lisensi kode ada di file `LICENSE`. Daftar tenant, nama dan merek dagang, serta foto satelit
tetap milik pemiliknya masing-masing dan tidak termasuk dalam lisensi tersebut.
