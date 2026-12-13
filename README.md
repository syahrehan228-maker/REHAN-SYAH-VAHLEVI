<div align="center">

# 🔐 Simulasi Enkripsi Pesan Instan

### Aritmetika Modular & Bilangan Prima pada Sistem Enkripsi Berbasis Web

*Melihat langsung bagaimana pesan "A" berubah menjadi **2790** lalu kembali menjadi "A".*

<br>

[![Coba Live Demo](https://img.shields.io/badge/🚀_COBA_LIVE_DEMO-Buka_Simulasi_Web-38BDF8?style=for-the-badge)](https://syahrehan228-maker.github.io/REHAN-SYAH-VAHLEVI/index.html)

<br>

![Matematika Diskrit](https://img.shields.io/badge/Matematika-Diskrit-8B5CF6?style=flat-square)
![Kriptografi](https://img.shields.io/badge/Topik-Kriptografi_RSA-10B981?style=flat-square)
![HTML](https://img.shields.io/badge/HTML5-E34F26?style=flat-square&logo=html5&logoColor=white)
![CSS](https://img.shields.io/badge/CSS3-1572B6?style=flat-square&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black)
![Tanpa Framework](https://img.shields.io/badge/Dependensi-Nol-38BDF8?style=flat-square)

<br>

<img src="Poster_Cryptography.png" alt="Poster Akademik" width="720">

</div>

---

## 📑 Daftar Isi

[Tentang Proyek](#-tentang-proyek) · [Fitur](#-fitur-unggulan) · [Panduan Pemula](#-panduan-untuk-pemula) · [Cara Kerja](#-cara-kerja) · [Konsep Matematika](#-konsep-matematika) · [Contoh Perhitungan](#-contoh-perhitungan) · [Simulasi Penyadap / Hack](#-simulasi-penyadap--hack) · [Menjalankan](#-menjalankan-proyek) · [Struktur](#-struktur-repositori) · [Catatan](#-catatan-penting) · [Penulis](#-penulis)

---

## 💡 Tentang Proyek

Setiap hari miliaran pesan instan dikirim lewat jaringan yang bisa disadap. Keamanannya bertumpu pada satu ide matematika sederhana namun kuat:

> **Mengalikan dua bilangan prima itu mudah, tetapi memecah hasilnya kembali menjadi dua bilangan prima itu sangat sulit.**

Proyek ini adalah **simulasi interaktif** yang membuat ide tersebut bisa dilihat dan dicoba. Kamu mengetik pesan, lalu menyaksikan pesan itu diacak menjadi sandi di jaringan, dan akhirnya dibuka kembali oleh penerima menggunakan kunci privat. Kamu juga bisa berperan sebagai penyadap yang mengubah sandi di tengah jalan. Tersedia legenda parameter, kamus istilah, dan panduan fitur agar pengunjung awam mudah mengikutinya.

Aplikasi web ini kini hadir dengan antarmuka bertema **🛡️ CYBER DEFENDER: RSA** yang menyediakan dua mode bermain dan belajar: **🎯 Mode Misi** (5 stage bertingkat) dan **🧪 Mode Bebas** (eksperimen tanpa batas).

Proyek ini dibuat sebagai **poster akademik mata kuliah Matematika Diskrit** dengan topik **Teknik Bilangan**.

### 🎯 Tujuan

| | |
|---|---|
| 🧩 **Memodelkan** | algoritma enkripsi kunci publik dengan bilangan prima dan kongruensi modular |
| 🎬 **Memvisualisasikan** | proses enkripsi dan dekripsi secara real-time dalam simulasi pengiriman pesan berbasis web |

---

## ✨ Fitur Unggulan

| | Fitur | Penjelasan |
|:--:|---|---|
| 🎯 | **Mode Misi (5 Stage) & Mode Bebas** | **Stage 1** *Kurir Poster* (`"A"` → `65` → `2790` → `65`)<br>**Stage 2** *Kata Rahasia*: kirim dan buka kata acak dengan batas waktu<br>**Stage 3** *Serangan Penyadap*: tangkal sabotase otomatis sebelum dekripsi<br>**Stage 4** *Pemburu Kunci*: faktorkan `n = 187` (`e = 7`) untuk membongkar kunci privat `d`<br>**Stage 5** *Bos Terakhir*: pakai pasangan prima sendiri, kirim ≥3 huruf, dan tangkal 2 kali sabotase<br>**Mode Bebas**: eksperimen tanpa XP, skor, nyawa, atau batas waktu |
| 🏅 | **XP, skor, dan lencana** | Di Mode Misi ada level, skor, combo, nyawa, dan timer. Progresnya bisa dilihat lewat **👤 Profil** |
| 🔢 | **Pilih bilangan prima sendiri** | Pakai *Preset pasangan prima* di **⚙️ Kunci (p,q)**, isi `p` dan `q` di *Kunci kustom*, atau klik dua prima di Saringan Eratosthenes |
| ⚙️ | **Kunci otomatis** | `n`, `φ(n)`, `e`, dan `d` dihitung seketika |
| 📱 | **Simulasi pengirim → jaringan → penerima** | Pesan mengalir dari **🛰️ Konsol Pengirim**, melewati **📡 Zona Radar & Penyadap**, ke **🏦 Brankas Penerima** dengan animasi paket sandi |
| 🕵️ | **Sudut pandang penyadap** | Di jaringan, yang terlihat hanya angka acak |
| 🛠️ | **Simulasi penyadap** | Tekan **😈 SIMULASI HACK** untuk mengubah 1 digit sandi, lalu pulihkan dengan **🛡️ TANGKAL & PULIHKAN** |
| 🔓 | **Dekripsi dengan kunci privat** | Tekan **🔓 DEKRIPSI** untuk membuka pesan dengan kunci `d` |
| 📊 | **Rincian per karakter** | Tab **💻 LOG TERMINAL** mencatat perhitungan `m → c → m` untuk setiap huruf |
| 🧭 | **Ringkasan visual 4 tahap** | Pesan asli → ASCII → sandi → kembali utuh, dengan analogi kotak surat |
| ▶️ | **Demo otomatis** | **▶ Uji Contoh Poster (“A”)**, **⚡ Uji Simulasi Hack**, dan **▶ Presentasi** |
| 🧮 | **Lab Aritmetika Modular** | Tab **🧪 LAB RUMUS**: pangkat modular, Extended Euclidean, dan Saringan Eratosthenes |
| 🛡️ | **Keamanan & Metrik** | Tab **🛡️ UJI KEAMANAN**: uji 95 karakter ASCII, serangan pemfaktoran `n`, dan analisis pola sandi |
| 💾 | **Alat Manual & Ekspor** | Tab **🧰 ALAT & EKSPOR**: teks ↔ sandi, unduh `.txt` dan `.json`, salin tautan, cetak atau simpan PDF |
| 🔊 | **Efek suara** | Bisa dinyalakan atau dimatikan lewat tombol **🔊 SFX** |
| ↺ | **Tombol Reset** | Di Mode Bebas mengulang simulasi dari awal, di Mode Misi mengulang stage yang sedang dimainkan |

---

## 🧭 Panduan untuk Pemula

Tekan tombol **? Panduan** di bar atas untuk membuka panduan cepat. Setiap kartunya punya tombol **Coba Sekarang** yang langsung membawa ke bagian terkait.

### Navigasi

| Bagian | Isi |
|---|---|
| **Tab utama** | **🎮 ARENA MISI** · **🧪 LAB RUMUS** · **🛡️ UJI KEAMANAN** · **🧰 ALAT & EKSPOR** · **💻 LOG TERMINAL** |
| **Tombol bar atas** | **🎯 Mode Misi / 🧪 Mode Bebas** · **⚙️ Kunci (p,q)** · **👤 Profil** · **? Panduan** · **🔊 SFX** |

### Legenda parameter

| Simbol | Arti sehari-hari |
|:--:|---|
| `p`, `q` | Dua bilangan prima rahasia |
| `n` | Hasil kali `p × q` |
| `φ(n)` | Batas hitung pengacak |
| `e` | Gembok publik, boleh diketahui siapa saja |
| `d` | Kunci emas rahasia, hanya milik penerima |

### Kamus istilah

| Istilah | Penjelasan |
|---|---|
| **Plaintext** | Pesan asli yang masih terbaca sebelum dikunci |
| **Kode ASCII** | Standar yang mengubah huruf menjadi angka, misalnya "A" = 65 |
| **Ciphertext** | Sandi teracak hasil perhitungan modulo, misalnya 2790 |
| **Aritmetika modular** | Hitungan melingkar seperti jarum jam (sisa pembagian) |

---

## 🔄 Cara Kerja

```mermaid
sequenceDiagram
    autonumber
    participant S as 📱 Pengirim
    participant N as 🌐 Jaringan
    participant H as 🕵️ Penyadap
    participant R as 📱 Penerima

    R->>S: Kirim kunci publik (e, n)
    Note over S: Pesan "A" menjadi m = 65
    S->>S: Enkripsi: c = m^e mod n
    S->>N: Kirim sandi c = 2790
    N-->>H: Hanya terlihat angka 2790
    N->>R: Sandi c = 2790 tiba
    R->>R: Dekripsi: m = c^d mod n
    Note over R: m = 65 menjadi "A"
```

Kunci publik `(e, n)` boleh diketahui siapa saja. Kunci privat `d` hanya dimiliki penerima.

---

## 🧮 Konsep Matematika

| Langkah | Tujuan | Rumus | Konsep Diskrit |
|:--:|---|---|---|
| **1** | Pilih dua bilangan prima berbeda | `p`, `q` | Bilangan prima |
| **2** | Hitung modulus | `n = p × q` | Perkalian |
| **3** | Hitung fungsi Euler | `φ(n) = (p−1)(q−1)` | Teorema Euler |
| **4** | Pilih kunci publik `e` | `FPB(e, φ(n)) = 1` | Algoritma Euclidean |
| **5** | Hitung kunci privat `d` | `e · d ≡ 1 (mod φ(n))` | Invers modulo |
| **6** | 🔒 **Enkripsi** | `c ≡ mᵉ (mod n)` | Kongruensi modular |
| **7** | 🔓 **Dekripsi** | `m ≡ cᵈ (mod n)` | Kongruensi modular |

> 🔑 **Kunci publik:** `(e, n)`  ·  **Kunci privat:** `(d, n)`

---

## 🧪 Contoh Perhitungan

Contoh ini sama dengan yang tampil di poster. Coba langsung dengan tombol **Uji Contoh Poster** di simulasi.

### Kunci

| Simbol | Nilai | Asal |
|:--:|:--:|---|
| `p`, `q` | **61**, **53** | Dua bilangan prima pilihan |
| `n` | **3233** | 61 × 53 |
| `φ(n)` | **3120** | 60 × 52 |
| `e` | **17** | FPB(17, 3120) = 1 |
| `d` | **2753** | 17 × 2753 = 46801 = 15 × 3120 + 1 |

### Perjalanan Pesan

```
   "A"    ──▶    65    ──▶    2790    ──▶    65    ──▶    "A"
 Plaintext      ASCII      Ciphertext      Hasil        Pesan
                 (m)      65¹⁷ mod 3233   2790²⁷⁵³       utuh
                                          mod 3233
```

| Tahap | Perhitungan | Hasil |
|---|---|:--:|
| Pesan | Huruf **A** dalam ASCII | `m = 65` |
| 🔒 Enkripsi | 65¹⁷ mod 3233 | `c = 2790` |
| 🌐 Di jaringan | Penyadap hanya melihat | `2790` |
| 🔓 Dekripsi | 2790²⁷⁵³ mod 3233 | `m = 65` |
| Pesan akhir | ASCII 65 | **"A"** ✅ |

<details>
<summary><b>🔍 Mengapa kunci ini benar? (klik untuk melihat pembuktian)</b></summary>

<br>

- **61 dan 53 adalah bilangan prima**, sehingga `φ(n) = (61−1)(53−1) = 3120`.
- **17 cocok sebagai `e`** karena 17 prima dan tidak habis membagi 3120, jadi FPB(17, 3120) = 1.
- **2753 adalah invers dari 17 modulo 3120** karena 17 × 2753 = 46801 = 15 × 3120 + 1, yaitu `e · d ≡ 1 (mod φ(n))`.
- Karena itu `(mᵉ)ᵈ ≡ m (mod n)`, sehingga dekripsi selalu mengembalikan pesan semula.

</details>

---

<a id="-simulasi-penyadap--hack"></a>

## 🛠️ Simulasi Penyadap / Hack

Apa yang terjadi kalau sandi diubah di tengah jalan? Fitur ini menjawabnya.

**Cara mencoba:**

1. Ketik pesan di **🛰️ Konsol Pengirim** (misalnya `"A"`), lalu tekan **⚡ ENKRIPSI & LUNCURKAN**.
2. Di panel tengah (**📡 Zona Radar & Penyadap**), penyadap hanya melihat angka ciphertext (misalnya `2790`). Ubah angka sandi langsung pada badge ciphertext, atau klik tombol **😈 SIMULASI HACK**.
3. Di **🏦 Brankas Penerima**, tekan **🔓 DEKRIPSI** untuk melihat peringatan **Data Dimanipulasi** dan status **🚨 Data Rusak!**.
4. Klik **🛡️ TANGKAL & PULIHKAN** untuk mengembalikan ciphertext ke nilai asli (atau gunakan tombol **⚡ Uji Simulasi Hack** untuk menjalankan demo otomatis 4 langkah).

> 🧪 Untuk bereksperimen dengan bebas, pilih **Mode Bebas**. Di **Mode Misi**, mendekripsi sandi yang sudah disabotase mengurangi 1 nyawa.

**Hasilnya** (contoh pesan "A"):

| | Sandi | Dekripsi | Pesan |
|---|:--:|---|:--:|
| ✅ Normal | `2790` | 2790²⁷⁵³ mod 3233 | **65 → "A"** |
| ❌ Diubah 1 digit | `2791` | 2791²⁷⁵³ mod 3233 | **768 → pesan rusak** |

Saat sandi diubah 1 digit saja (`2790` menjadi `2791`), hasil dekripsi berubah menjadi `768` (karakter rusak):

- Kotak hasil dekripsi di **🏦 Brankas Penerima** menyala **merah** dengan status **"Peringatan: Data Dimanipulasi"**.
- Kartu tahap ke-4 pada **Ringkasan Visual** otomatis berubah menjadi **"4 · Pesan rusak!"**.

Peringatan ini muncul karena simulasi menyimpan sandi asli sebagai pembanding.

> 💡 **Pelajaran penting:** RSA murni menjaga **kerahasiaan** pesan (penyadap tidak bisa membacanya), tetapi **tidak menjamin keutuhan** pesan. Penerima tidak otomatis tahu bahwa sandi telah diubah. Karena itu sistem nyata menambahkan **tanda tangan digital** atau **MAC** untuk mendeteksi manipulasi. **Padding acak (OAEP)** juga dipakai agar huruf yang sama tidak selalu menghasilkan sandi yang sama, dan sandi yang diubah umumnya ditolak saat dekripsi.

---

## 🚀 Menjalankan Proyek

### ☁️ Langsung di browser

Klik tombol **Coba Live Demo** di bagian atas halaman ini.

### 💻 Secara lokal

```bash
# 1. Clone repositori
git clone https://github.com/syahrehan228-maker/REHAN-SYAH-VAHLEVI.git

# 2. Masuk ke folder
cd REHAN-SYAH-VAHLEVI

# 3. Buka index.html di browser favoritmu
```

Tidak perlu instalasi, server, atau `npm`. Cukup satu file `index.html`.

---

## 📁 Struktur Repositori

```
REHAN-SYAH-VAHLEVI/
├── 📄 index.html               # Aplikasi simulasi (HTML + CSS + JavaScript)
├── 🖼️ Poster_Cryptography.png  # Poster akademik
└── 📘 README.md                # Dokumentasi
```

---

<a id="-catatan-penting"></a>

## ⚠️ Catatan Penting

> **Proyek ini untuk edukasi.** Bilangan prima yang dipakai sengaja kecil supaya perhitungannya mudah diikuti. Dengan angka sekecil ini, enkripsi bisa dibobol dalam sekejap, sehingga **tidak aman untuk data nyata**. RSA sungguhan memakai bilangan prima ratusan digit.

Syarat simulasi: `p ≠ q` dan `n = p × q ≥ 128` agar seluruh kode ASCII dapat dienkripsi.

---

## ✅ Kesimpulan

Penerapan bilangan prima dan aritmetika modular terbukti mampu mengamankan pertukaran pesan digital secara **efektif**, **cepat**, dan **akurat** dari risiko pembacaan oleh pihak yang tidak berwenang.

---

## 👤 Penulis

<div align="center">

**Rehan Syah Vahlevi**

NIM `F1E126073` · Kelas `R-001`

Program Studi Sistem Informasi — Universitas Jambi

<br>

*Dibuat untuk mata kuliah Matematika Diskrit* 🎓

</div>
