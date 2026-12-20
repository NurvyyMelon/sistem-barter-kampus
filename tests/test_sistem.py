"""Pengujian fungsional dan penerapan konsep OOP pada Sistem Barter Kampus."""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from barang import Barang
from exceptions import TransaksiTidakValidError
from pengguna import Admin, Mahasiswa, Pengguna
from sistem_kampus import SistemBarterKampus
from transaksi import IPenilaianTransaksi, Transaksi, TransaksiBarter, TransaksiJualBeli


class TestSistemBarterKampus(unittest.TestCase):
    def setUp(self) -> None:
        self.sistem = SistemBarterKampus()
        self.admin = self.sistem.autentikasi("ADM01", "admin123")
        self.raka = self.sistem.autentikasi("MHS01", "raka123")
        self.dinda = self.sistem.autentikasi("MHS02", "dinda123")
        self.farhan = self.sistem.autentikasi("MHS03", "farhan123")

    def test_encapsulation_dan_validasi(self) -> None:
        with self.assertRaises(ValueError):
            self.raka.set_password("123")
        barang = self.sistem.cari_barang_by_kode("BRG-001")
        with self.assertRaises(ValueError):
            barang.set_harga_taksiran(-5000)

    def test_inheritance_dan_abstraction(self) -> None:
        self.assertIsInstance(self.admin, Pengguna)
        self.assertIsInstance(self.raka, Pengguna)
        with self.assertRaises(TypeError):
            Pengguna("X01", "Coba", "rahasia1")  # abstract class
        with self.assertRaises(TypeError):
            IPenilaianTransaksi()  # interface

    def test_cari_barang_overloading_style(self) -> None:
        hasil_nama = self.raka.cari_barang(self.sistem.daftar_barang, "Buku")
        self.assertEqual(len(hasil_nama), 1)
        hasil_kategori = self.raka.cari_barang(
            self.sistem.daftar_barang, "", kategori="Elektronik"
        )
        self.assertEqual(len(hasil_kategori), 2)

    def test_jual_beli_dan_konfirmasi(self) -> None:
        trx = self.sistem.buat_jual_beli(
            self.raka, "BRG-005", 70000, "Perpustakaan Pusat UMY"
        )
        self.assertIsInstance(trx, TransaksiJualBeli)
        self.assertIsInstance(trx, Transaksi)
        self.assertIsInstance(trx, IPenilaianTransaksi)
        self.assertEqual(trx.hitung_nilai(), 70000.0)
        self.assertIn("Pengajuan Jual Beli", trx.proses_transaksi())

        self.sistem.konfirmasi_transaksi(self.dinda, trx.get_kode_transaksi(), True)
        self.assertEqual(trx.get_status(), "Disetujui")
        self.assertFalse(self.sistem.cari_barang_by_kode("BRG-005").is_tersedia())

    def test_barter_dan_konfirmasi(self) -> None:
        # Raka menukar Mouse (BRG-003, 140k) + 70k dengan Kalkulator Dinda (BRG-002, 210k)
        trx = self.sistem.buat_barter(self.raka, "BRG-002", "BRG-003", 70000)
        self.assertIsInstance(trx, TransaksiBarter)
        self.assertEqual(trx.hitung_nilai(), 0.0)
        self.assertIn("sepadan", trx.ringkasan_nilai())

        self.sistem.konfirmasi_transaksi(self.dinda, trx.get_kode_transaksi(), True)
        self.assertEqual(trx.get_status(), "Disetujui")
        self.assertFalse(self.sistem.cari_barang_by_kode("BRG-002").is_tersedia())
        self.assertFalse(self.sistem.cari_barang_by_kode("BRG-003").is_tersedia())

    def test_exception_transaksi_tidak_valid(self) -> None:
        # Beli barang sendiri
        with self.assertRaises(TransaksiTidakValidError):
            self.sistem.buat_jual_beli(self.raka, "BRG-001", 65000, "Kantin")
        # Barter ke barang yang hanya jual (BRG-005)
        with self.assertRaises(TransaksiTidakValidError):
            self.sistem.buat_barter(self.raka, "BRG-005", "BRG-001", 0)

    def test_admin_moderasi(self) -> None:
        berhasil = self.admin.hapus_barang_pelanggaran(
            self.sistem.daftar_barang, "BRG-004"
        )
        self.assertTrue(berhasil)
        self.assertIsNone(self.sistem.cari_barang_by_kode("BRG-004"))
        self.assertEqual(len(self.farhan.get_daftar_barang()), 0)

    def test_static_counter(self) -> None:
        self.assertGreater(Barang.get_total_barang(), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
