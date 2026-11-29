# Algoritma Dijkstra: Jalur Terpendek Antar Kecamatan Kota Jambi

Proyek Matematika Diskrit (Teori Graf)

**Nama:** Rehan Syah Vahlevi
**NIM:** F1E126073

## Deskripsi
Program ini memodelkan 11 kecamatan di Kota Jambi sebagai graf
berbobot (simpul = kecamatan, sisi = jalan penghubung, bobot = jarak
dalam km), lalu mencari jarak dan jalur terpendek dari Pasar Jambi
ke semua kecamatan dengan algoritma Dijkstra.

> Catatan: bobot jarak bersifat ilustratif untuk pembelajaran,
> bukan jarak jalan sebenarnya.

## Cara Menjalankan
    python dijkstra.py

Butuh Python 3 (hanya memakai pustaka bawaan `heapq`).

## Contoh Hasil
| Kecamatan     | Jarak | Jalur                                   |
|---------------|-------|-----------------------------------------|
| Pelayangan    | 2 km  | Pasar Jambi - Pelayangan                |
| Danau Sipin   | 3 km  | Pasar Jambi - Danau Sipin               |
| Jambi Timur   | 3 km  | Pasar Jambi - Jambi Timur               |
| Jelutung      | 3 km  | Pasar Jambi - Jelutung                  |
| Danau Teluk   | 5 km  | Pasar Jambi - Pelayangan - Danau Teluk  |
| Telanaipura   | 5 km  | Pasar Jambi - Telanaipura               |
| Paal Merah    | 8 km  | Pasar Jambi - Jelutung - Paal Merah     |
| Jambi Selatan | 9 km  | Pasar Jambi - Jelutung - Jambi Selatan  |
| Kota Baru     | 11 km | Pasar Jambi - Telanaipura - Kota Baru   |
| Alam Barajo   | 14 km | Pasar Jambi - Jelutung - Paal Merah - Alam Barajo |

## Langkah Algoritma
1. Set jarak sumber = 0, simpul lain = tak hingga.
2. Pilih simpul dengan jarak terkecil yang belum diproses.
3. Relaksasi tetangga: d(v) = min(d(v), d(u) + w).
4. Ulangi sampai semua simpul selesai.
