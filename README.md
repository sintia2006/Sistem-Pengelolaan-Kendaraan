# SISTEM INFORMASI PENGELOLAAN KENDARAAN

## Deskripsi Proyek

Sistem Informasi Pengelolaan Kendaraan merupakan aplikasi desktop berbasis Python yang dibuat untuk membantu proses pengelolaan data dan aktivitas kendaraan. Aplikasi ini menggunakan konsep Object Oriented Programming (OOP) dan library Tkinter sebagai antarmuka grafis (GUI).

Aplikasi ini dirancang untuk memudahkan pengguna dalam mengelola data kendaraan, mencatat kendaraan keluar dan masuk, serta melihat riwayat aktivitas kendaraan.

## Tujuan

1. Mempermudah pengelolaan data kendaraan.
2. Mencatat aktivitas kendaraan keluar dan masuk.
3. Mengetahui status ketersediaan kendaraan.
4. Menyimpan riwayat transaksi kendaraan selama aplikasi berjalan.
5. Menerapkan konsep Object Oriented Programming (OOP) dalam Python.

## Teknologi yang Digunakan

- **Bahasa Pemrograman:** Python
- **GUI:** Tkinter
- **Library:** datetime
- **Editor:** Visual Studio Code
- **Konsep:** Object Oriented Programming (OOP)

## Fitur Aplikasi

### 1. Dashboard
Menampilkan ringkasan informasi kendaraan, meliputi:
- Total kendaraan.
- Kendaraan tersedia.
- Kendaraan sedang digunakan.
- Jumlah aktivitas transaksi.

### 2. Data Kendaraan
Digunakan untuk melihat dan menambahkan data kendaraan, meliputi:
- Kode kendaraan.
- Nomor polisi.
- Nama atau merek kendaraan.
- Jenis kendaraan.
- Tahun kendaraan.
- Status kendaraan.
- Unit penanggung jawab untuk kendaraan dinas.

### 3. Kendaraan Keluar
Digunakan untuk mencatat kendaraan yang akan digunakan dengan memasukkan:
- Nama pengguna atau pengemudi.
- Kode kendaraan.
- Tujuan penggunaan.

### 4. Kendaraan Masuk
Digunakan untuk mencatat kendaraan yang telah kembali dengan memasukkan:
- Nama pengguna atau pengemudi.
- Kode kendaraan.
- Kondisi kendaraan saat kembali.

### 5. Riwayat Aktivitas
Menampilkan catatan transaksi kendaraan keluar dan masuk, termasuk waktu transaksi, nama pengguna, kode kendaraan, nomor polisi, dan keterangan.

## Penerapan Konsep OOP

Aplikasi ini menerapkan beberapa konsep utama OOP:

1. **Class:** Terdapat class Kendaraan, KendaraanDinas, Pengguna, PengelolaKendaraan, dan AplikasiKendaraan.
2. **Object:** Objek dibuat dari class untuk merepresentasikan kendaraan, pengguna, dan aplikasi.
3. **Encapsulation:** Atribut `_status` dikelola melalui property dan method.
4. **Inheritance:** Class KendaraanDinas mewarisi class Kendaraan.
5. **Polymorphism:** Method `tampilkan_info()` pada class KendaraanDinas melakukan override terhadap method dari class induk.

## Struktur Program

```text
Sistem-Pengelolaan-Kendaraan/
│
├── sistem_pengelolaan_kendaraan.py
└── README.md
```

## Persyaratan Sistem

Sebelum menjalankan aplikasi, pastikan perangkat telah memiliki:

- Python versi 3.10 atau lebih baru.
- Visual Studio Code (opsional).
- Tkinter yang tersedia pada instalasi Python.

## Cara Instalasi dan Menjalankan

1. Download atau salin file proyek.
2. Buka folder proyek menggunakan Visual Studio Code.
3. Buka terminal pada folder proyek.
4. Jalankan perintah berikut:

```bash
python sistem_pengelolaan_kendaraan.py
```

5. Tunggu hingga jendela aplikasi terbuka.
6. Aplikasi siap digunakan.

## Data Awal

Aplikasi menyediakan beberapa data kendaraan contoh:

| Kode | Kendaraan | Jenis |
|---|---|---|
| K001 | Toyota Avanza | Mobil |
| K002 | Mitsubishi L300 | Mobil Operasional |
| K003 | Honda Vario | Motor |
| K004 | Toyota Hilux | Mobil |

## Tampilan Aplikasi

Aplikasi menggunakan desain antarmuka modern dengan kombinasi warna navy, biru, dan putih. Navigasi tersedia pada bagian sidebar untuk memudahkan pengguna berpindah halaman.

## Catatan

Aplikasi ini masih menggunakan penyimpanan data sementara di dalam memori program. Oleh karena itu, data kendaraan tambahan dan riwayat transaksi akan kembali ke data awal ketika aplikasi ditutup. Aplikasi belum menggunakan database permanen.

## Kesimpulan

Sistem Informasi Pengelolaan Kendaraan merupakan aplikasi desktop sederhana yang membantu pengelolaan kendaraan melalui fitur data kendaraan, pencatatan kendaraan keluar dan masuk, serta riwayat aktivitas.

Melalui proyek ini, konsep Object Oriented Programming dalam Python dapat diterapkan secara langsung, khususnya Class, Object, Encapsulation, Inheritance, dan Polymorphism.

---

**Nama Proyek:** Sistem Informasi Pengelolaan Kendaraan  
**Bahasa Pemrograman:** Python  
**Framework GUI:** Tkinter  
**Jenis Aplikasi:** Desktop Application
## Tampilan Program

![Dashboard Sistem Pengelolaan Kendaraan](Screenshot.png)
