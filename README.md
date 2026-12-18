# RentGear — Sistem Penyewaan Alat Studio

Proyek Akhir Praktikum Pemrograman Berorientasi Objek (PBO).
Aplikasi desktop Python dengan paradigma OOP dan antarmuka grafis Tkinter untuk mengelola penyewaan kamera dan alat musik.

## Fitur

- Input data penyewa (nama, No HP, NIK) dengan validasi.
- Pemilihan alat dari katalog Kamera dan Alat Musik.
- Pengaturan lama sewa, hari keterlambatan, dan diskon member.
- Input **jaminan kartu identitas** (KTP, SIM, KTM, atau Kartu Pelajar) beserta validasi jenis dan panjang nomor.
- Perhitungan biaya sewa, denda keterlambatan, dan cetak struk otomatis.
- NIK dan nomor kartu jaminan disamarkan di struk (hanya 4 digit terakhir yang tampil).

## Struktur Proyek

```
.
├── model.py            # Backend OOP: Alat, Kamera, AlatMusik, Penyewa, Jaminan, Penyewaan
├── main_gui.py         # Antarmuka grafis Tkinter (class AplikasiUtama)
├── Test_model.py       # Pengujian logika backend
├── uml/                # Diagram Class, Use Case, dan Activity (PNG & SVG)
└── screenshots/        # Screenshot tampilan dan skenario pengujian
```

## Cara Menjalankan

Prasyarat: Python 3 dengan modul standar `tkinter`.

```bash
python3 main_gui.py
```

Menjalankan pengujian backend:

```bash
python3 Test_model.py
```

## Konsep OOP yang Diterapkan

- **Class & Object**: 6 class (`Alat`, `Kamera`, `AlatMusik`, `Penyewa`, `Jaminan`, `Penyewaan`) beserta constructor `__init__`.
- **Enkapsulasi**: atribut private (`__`) dan protected (`_`) dengan getter/setter bervalidasi.
- **Inheritance**: `Kamera` dan `AlatMusik` mewarisi `Alat`.
- **Polimorfisme**: overriding `hitung_sewa()` dan `info()` pada subclass.
- **Abstraksi**: validasi aturan bisnis terpusat di `model.py`, terpisah dari GUI.
