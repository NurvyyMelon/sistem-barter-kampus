"""Antarmuka console untuk Sistem Barter dan Jual Beli Barang Antar Mahasiswa."""

import getpass
import sys

from exceptions import TransaksiTidakValidError
from pengguna import Admin, Mahasiswa, Pengguna
from sistem_kampus import SistemBarterKampus


def baca_password(prompt: str = "Password : ") -> str:
    """Membaca password secara tersembunyi saat dijalankan di terminal interaktif."""
    if sys.stdin.isatty():
        return getpass.getpass(prompt)
    return input(prompt).strip()


def tampilkan_daftar_barang(daftar: list) -> None:
    if not daftar:
        print("Belum ada barang yang sesuai.")
        return
    for barang in daftar:
        print(" -", barang.info())


def menu_kelola_barang(sistem: SistemBarterKampus, mhs: Mahasiswa) -> None:
    while True:
        print("\n--- KELOLA BARANG MILIK SENDIRI ---")
        print("1. Lihat Barang Saya")
        print("2. Tambah Barang Baru")
        print("3. Ubah Harga / Kondisi Barang")
        print("4. Hapus Barang")
        print("0. Kembali")
        pilih = input("Pilih menu: ").strip()

        if pilih == "1":
            tampilkan_daftar_barang(mhs.get_daftar_barang())
        elif pilih == "2":
            try:
                nama = input("Nama barang    : ").strip()
                kategori = input("Kategori       : ").strip()
                harga = float(input("Harga taksiran : ").strip())
                kondisi = input("Kondisi [Baik] : ").strip() or "Baik"
                barter_in = input("Terima barter? (y/n) [y]: ").strip().lower()
                bisa_barter = barter_in != "n"
                barang = sistem.daftarkan_barang(
                    mhs, nama, kategori, harga, kondisi, bisa_barter
                )
                print("Barang berhasil ditambahkan:", barang.info())
            except ValueError as err:
                print(f"Gagal menambah barang: {err}")
        elif pilih == "3":
            kode = input("Kode barang yang diubah: ").strip()
            barang = sistem.cari_barang_by_kode(kode)
            if (
                barang is None
                or barang.get_pemilik().get_id_pengguna() != mhs.get_id_pengguna()
            ):
                print("Barang tidak ditemukan atau bukan milik Anda.")
                continue
            try:
                harga_baru = input("Harga baru (kosongkan jika tetap): ").strip()
                if harga_baru:
                    barang.set_harga_taksiran(float(harga_baru))
                kondisi_baru = input("Kondisi baru (kosongkan jika tetap): ").strip()
                if kondisi_baru:
                    barang.set_kondisi(kondisi_baru)
                print("Data barang diperbarui:", barang.info())
            except ValueError as err:
                print(f"Input tidak valid: {err}")
        elif pilih == "4":
            kode = input("Kode barang yang dihapus: ").strip()
            if sistem.hapus_barang_mahasiswa(mhs, kode):
                print(f"Barang {kode.upper()} berhasil dihapus.")
            else:
                print("Barang tidak ditemukan atau bukan milik Anda.")
        elif pilih == "0":
            break
        else:
            print("Pilihan tidak dikenali.")


def jalankan_sesi_admin(sistem: SistemBarterKampus, admin: Admin) -> None:
    while True:
        admin.tampilkan_menu()
        pilih = input("Pilih menu: ").strip()

        if pilih == "1":
            print("\n--- SEMUA BARANG TERDAFTAR ---")
            tampilkan_daftar_barang(sistem.daftar_barang)
        elif pilih == "2":
            kode = input("Masukkan kode barang yang melanggar: ").strip()
            if admin.hapus_barang_pelanggaran(sistem.daftar_barang, kode):
                print(f"Barang {kode.upper()} berhasil dihapus oleh admin.")
            else:
                print("Kode barang tidak ditemukan.")
        elif pilih == "3":
            print("\n--- DAFTAR PENGGUNA ---")
            for p in sistem.daftar_pengguna:
                peran = "Admin" if isinstance(p, Admin) else f"Mahasiswa ({p.get_nim()})"
                print(f" - [{p.get_id_pengguna()}] {p.get_nama()} | {peran}")
        elif pilih == "4":
            print("\n" + admin.lihat_semua_transaksi(sistem.daftar_transaksi))
        elif pilih == "0":
            print("Logout berhasil.")
            break
        else:
            print("Pilihan tidak dikenali.")


def jalankan_sesi_mahasiswa(sistem: SistemBarterKampus, mhs: Mahasiswa) -> None:
    while True:
        mhs.tampilkan_menu()
        pilih = input("Pilih menu: ").strip()

        if pilih == "1":
            print("\n--- BARANG TERSEDIA DI KAMPUS ---")
            tersedia = [b for b in sistem.daftar_barang if b.is_tersedia()]
            tampilkan_daftar_barang(tersedia)
        elif pilih == "2":
            kata = input("Kata kunci nama barang (boleh kosong): ").strip()
            kat = input("Filter kategori (boleh kosong)       : ").strip() or None
            hasil = mhs.cari_barang(sistem.daftar_barang, kata, kat)
            print(f"\n--- HASIL PENCARIAN ({len(hasil)} barang) ---")
            tampilkan_daftar_barang(hasil)
        elif pilih == "3":
            menu_kelola_barang(sistem, mhs)
        elif pilih == "4":
            try:
                kode = input("Kode barang yang ingin dibeli : ").strip()
                nominal = float(input("Nominal tawaran (Rp)          : ").strip())
                lokasi = (
                    input("Lokasi COD [Lobi Gedung F4]   : ").strip()
                    or "Lobi Gedung F4 UMY"
                )
                trx = sistem.buat_jual_beli(mhs, kode, nominal, lokasi)
                print("\n" + trx.proses_transaksi())
            except (ValueError, TransaksiTidakValidError) as err:
                print(f"Pengajuan gagal: {err}")
        elif pilih == "5":
            try:
                kode_diminta = input("Kode barang yang diinginkan   : ").strip()
                print("Barang milik Anda yang tersedia:")
                milik = [b for b in mhs.get_daftar_barang() if b.is_tersedia()]
                tampilkan_daftar_barang(milik)
                kode_tawaran = input("Kode barang Anda untuk barter : ").strip()
                tambah_in = input("Tambahan uang (Rp) [0]        : ").strip()
                tambahan = float(tambah_in) if tambah_in else 0.0
                trx = sistem.buat_barter(mhs, kode_diminta, kode_tawaran, tambahan)
                print("\n" + trx.proses_transaksi())
            except (ValueError, TransaksiTidakValidError) as err:
                print(f"Pengajuan barter gagal: {err}")
        elif pilih == "6":
            masuk = sistem.tawaran_masuk(mhs)
            if not masuk:
                print("Tidak ada tawaran transaksi yang menunggu konfirmasi.")
                continue
            print("\n--- TAWARAN MASUK ---")
            for t in masuk:
                print(" -", t.info_transaksi())
            kode = input("Masukkan kode transaksi : ").strip()
            keputusan = input("Setujui transaksi? (y/n): ").strip().lower()
            try:
                trx = sistem.konfirmasi_transaksi(mhs, kode, keputusan == "y")
                print(f"Status transaksi {trx.get_kode_transaksi()}: {trx.get_status()}.")
            except TransaksiTidakValidError as err:
                print(f"Konfirmasi gagal: {err}")
        elif pilih == "7":
            riwayat = sistem.riwayat_mahasiswa(mhs)
            print("\n--- RIWAYAT TRANSAKSI SAYA ---")
            if not riwayat:
                print("Belum ada riwayat transaksi.")
            else:
                for t in riwayat:
                    print(" -", t.info_transaksi())
        elif pilih == "0":
            print("Logout berhasil.")
            break
        else:
            print("Pilihan tidak dikenali.")


def main() -> None:
    sistem = SistemBarterKampus()
    print("=======================================================")
    print("  SISTEM BARTER & JUAL BELI BARANG MAHASISWA KAMPUS")
    print("=======================================================")
    print("Akun demo: ADM01/admin123 | MHS01/raka123 | MHS02/dinda123")

    while True:
        print("\n[1] Login   [0] Keluar")
        aksi = input("Pilih: ").strip()
        if aksi == "0":
            print("Terima kasih telah menggunakan sistem.")
            break
        if aksi != "1":
            print("Pilihan tidak valid.")
            continue

        uid = input("ID Pengguna : ").strip()
        pw = baca_password("Password    : ")
        pengguna: Pengguna | None = sistem.autentikasi(uid, pw)
        if pengguna is None:
            print("Login gagal. Periksa kembali ID atau password Anda.")
            continue

        if isinstance(pengguna, Admin):
            jalankan_sesi_admin(sistem, pengguna)
        elif isinstance(pengguna, Mahasiswa):
            jalankan_sesi_mahasiswa(sistem, pengguna)


if __name__ == "__main__":
    main()
