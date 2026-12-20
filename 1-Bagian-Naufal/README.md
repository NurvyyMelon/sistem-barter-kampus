# Sistem Barter dan Jual Beli Barang Antar Mahasiswa Kampus

Aplikasi berbasis console (CLI) dengan Python yang menerapkan konsep Pemrograman Berorientasi Objek (Encapsulation, Inheritance, Polymorphism, dan Abstraction) untuk membantu mahasiswa menjual, membeli, atau menukar barang bekas layak pakai di lingkungan kampus.

## Struktur Proyek

```text
sistem-barter-kampus/
├── src/
│   ├── exceptions.py       # Custom exception TransaksiTidakValidError
│   ├── pengguna.py         # Pengguna (abstract), Admin, Mahasiswa
│   ├── barang.py           # Barang
│   ├── transaksi.py        # IPenilaianTransaksi, Transaksi (abstract), TransaksiJualBeli, TransaksiBarter
│   ├── sistem_kampus.py    # Pengelola koleksi data dan data awal
│   └── main.py             # Entry point aplikasi console
├── tests/
│   └── test_sistem.py      # Unit test fungsional dan pilar OOP
├── uml/
│   ├── class_diagram.puml
│   ├── class_diagram.png
│   ├── usecase_diagram.puml
│   └── usecase_diagram.png
├── assets/
│   ├── output_program_1.png  # Cuplikan output eksekusi (Sesi Mahasiswa)
│   └── output_program_2.png  # Cuplikan output eksekusi (Konfirmasi & Admin)
└── laporan/
    └── Laporan_PBO_Sistem_Barter_Jual_Beli_Kampus.docx
```

## Cara Menjalankan

Pastikan Python 3.10 ke atas sudah terpasang, lalu jalankan dari folder root proyek:

```bash
python src/main.py
```

Untuk menjalankan pengujian otomatis:

```bash
python tests/test_sistem.py
```

## Akun Demo

| ID Pengguna | Password | Peran |
| :--- | :--- | :--- |
| `ADM01` | `admin123` | Admin |
| `MHS01` | `raka123` | Mahasiswa (Raka Pratama) |
| `MHS02` | `dinda123` | Mahasiswa (Dinda Lestari) |
| `MHS03` | `farhan123` | Mahasiswa (Farhan Nugroho) |
