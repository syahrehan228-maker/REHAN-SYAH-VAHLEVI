[![Coba Live Demo](https://img.shields.io/badge/🚀_COBA_LIVE_DEMO-Buka_Simulasi_Web-38BDF8?style=for-the-badge)](https://syahrehan228-maker.github.io/REHAN-SYAH-VAHLEVI/index.html)

# 🔐 Simulasi Enkripsi Pesan Instan Berbasis Web

**Implementasi Aritmetika Modular dan Bilangan Prima pada Sistem Enkripsi Pesan Instan Berbasis Web**

Poster akademik mata kuliah **Matematika Diskrit** (topik: Teknik Bilangan · Kriptografi).

| | |
|---|---|
| **Nama** | Rehan Syah Vahlevi |
| **NIM** | F1E126073 |
| **Kelas** | R-001 |
| **Program Studi** | Sistem Informasi — Universitas Jambi |

🌐 **Live demo:** [syahrehan228-maker.github.io/REHAN-SYAH-VAHLEVI](https://syahrehan228-maker.github.io/REHAN-SYAH-VAHLEVI/index.html)

![Poster](Poster_Cryptography.png)

---

## 📖 Deskripsi

Aplikasi web interaktif yang mendemonstrasikan cara kerja **enkripsi kunci publik (RSA)** menggunakan bilangan prima dan kongruensi modular. Pengguna dapat mengetik pesan, melihatnya diacak menjadi *ciphertext* saat melewati jaringan, lalu dikembalikan menjadi pesan asli oleh penerima.

## 🎯 Tujuan

- Memodelkan algoritma enkripsi kunci publik dengan bilangan prima dan aritmetika modular.
- Memvisualisasikan proses enkripsi dan dekripsi secara real-time dalam simulasi pengiriman pesan.

## ✨ Fitur

- Pilih bilangan prima **p** dan **q** sendiri, atau acak pasangannya.
- Kunci (**n, φ(n), e, d**) dihitung otomatis.
- Pengirim → jaringan → penerima dengan animasi paket sandi.
- Mode **"Intip sebagai Hacker"**: penyadap hanya melihat ciphertext.
- Dekripsi otomatis atau manual dengan kunci privat.
- Tabel perhitungan karakter demi karakter.
- Tombol **Uji Contoh Poster** (huruf "A").

## 🧮 Konsep Matematika

1. Pilih dua bilangan prima berbeda **p** dan **q**.
2. Hitung modulus **n = p × q** dan **φ(n) = (p−1)(q−1)**.
3. Pilih **e** dengan **FPB(e, φ(n)) = 1** (algoritma Euclidean).
4. Hitung kunci privat **d** dengan **e · d ≡ 1 (mod φ(n))** (Euclidean yang diperluas).
5. **Enkripsi:** `c ≡ mᵉ (mod n)`
6. **Dekripsi:** `m ≡ cᵈ (mod n)`

**Contoh (sama dengan poster):**

| Parameter | Nilai |
|---|---|
| p, q | 61, 53 |
| n | 3233 |
| φ(n) | 3120 |
| e | 17 |
| d | 2753 |
| Pesan "A" | m = 65 (ASCII) |
| Ciphertext | c = 65¹⁷ mod 3233 = **2790** |
| Dekripsi | 2790²⁷⁵³ mod 3233 = **65** → "A" |

> Catatan: n = p × q harus ≥ 128 agar semua kode ASCII dapat dienkripsi.

## 🛠️ Teknologi

`HTML` · `CSS` · `JavaScript` (tanpa framework, satu file `index.html`).

## ▶️ Cara Menjalankan

**Online:** https://syahrehan228-maker.github.io/REHAN-SYAH-VAHLEVI/index.html

**Lokal:**

```bash
git clone https://github.com/syahrehan228-maker/REHAN-SYAH-VAHLEVI.git
cd REHAN-SYAH-VAHLEVI
# buka index.html di browser
```

## 📁 Struktur Repositori

```
├── index.html               # Aplikasi simulasi
├── Poster_Cryptography.png  # Poster akademik
└── README.md
```

## ⚠️ Catatan

Proyek ini bersifat **edukasi**. Bilangan prima yang dipakai sangat kecil agar mudah dipahami, sehingga **tidak aman** untuk penggunaan nyata. RSA sungguhan memakai bilangan prima ratusan digit.

## ✅ Kesimpulan

Penerapan bilangan prima dan aritmetika modular terbukti mampu mengamankan pertukaran pesan digital secara **efektif, cepat, dan akurat** dari risiko pembacaan pihak yang tidak berwenang.
