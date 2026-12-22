"""Pengelola data utama dan alur operasional Sistem Barter & Jual Beli Kampus."""

from barang import Barang
from exceptions import TransaksiTidakValidError
from pengguna import Admin, Mahasiswa, Pengguna
from transaksi import Transaksi, TransaksiBarter, TransaksiJualBeli


class SistemBarterKampus:
    """Menyimpan koleksi pengguna, barang, serta transaksi selama program aktif."""

    def __init__(self) -> None:
        self.daftar_pengguna: list[Pengguna] = []
        self.daftar_barang: list[Barang] = []
        self.daftar_transaksi: list[Transaksi] = []
        self._nomor_barang = 0
        self._nomor_transaksi = 0
        self._muat_data_awal()

    def _buat_kode_barang(self) -> str:
        self._nomor_barang += 1
        return f"BRG-{self._nomor_barang:03d}"

    def _buat_kode_transaksi(self) -> str:
        self._nomor_transaksi += 1
        return f"TRX-{self._nomor_transaksi:03d}"

    def _muat_data_awal(self) -> None:
        admin = Admin("ADM01", "Siti Rahma", "admin123", "Kemahasiswaan FT")
        mhs1 = Mahasiswa(
            "MHS01", "Raka Pratama", "raka123", "20240140011", "Teknologi Informasi"
        )
        mhs2 = Mahasiswa(
            "MHS02", "Dinda Lestari", "dinda123", "20240140024", "Teknologi Informasi"
        )
        mhs3 = Mahasiswa(
            "MHS03", "Farhan Nugroho", "farhan123", "20230140058", "Teknik Mesin"
        )
        self.daftar_pengguna.extend([admin, mhs1, mhs2, mhs3])

        data_barang_awal = [
            (
                "Buku Algoritma & Struktur Data",
                "Buku",
                65000,
                mhs1,
                "Mulus, tidak ada coretan",
                True,
            ),
            (
                "Kalkulator Ilmiah Casio fx-991EX",
                "Alat Kuliah",
                210000,
                mhs2,
                "Normal, dus masih ada",
                True,
            ),
            (
                "Mouse Wireless Logitech M331",
                "Elektronik",
                140000,
                mhs1,
                "Pemakaian 4 bulan",
                True,
            ),
            (
                "Jas Lab Teknik Ukuran L",
                "Perlengkapan",
                85000,
                mhs3,
                "Bersih, jarang dipakai",
                True,
            ),
            (
                "Stand Laptop Aluminium Lipat",
                "Elektronik",
                75000,
                mhs2,
                "Baik",
                False,
            ),
        ]

        for nama, kat, harga, pemilik, kondisi, barter in data_barang_awal:
            self.daftarkan_barang(pemilik, nama, kat, harga, kondisi, barter)

    def autentikasi(self, id_pengguna: str, password: str) -> Pengguna | None:
        for pengguna in self.daftar_pengguna:
            if pengguna.login(id_pengguna, password):
                return pengguna
        return None

    def cari_barang_by_kode(self, kode_barang: str) -> Barang | None:
        for barang in self.daftar_barang:
            if barang.get_kode_barang().upper() == kode_barang.upper():
                return barang
        return None

    def daftarkan_barang(
        self,
        pemilik: Mahasiswa,
        nama_barang: str,
        kategori: str,
        harga_taksiran: float,
        kondisi: str = "Baik",
        bisa_barter: bool = True,
    ) -> Barang:
        kode = self._buat_kode_barang()
        barang = Barang(
            kode, nama_barang, kategori, harga_taksiran, pemilik, kondisi, bisa_barter
        )
        pemilik.tambah_barang(barang)
        self.daftar_barang.append(barang)
        return barang

    def hapus_barang_mahasiswa(self, pemilik: Mahasiswa, kode_barang: str) -> bool:
        for i, barang in enumerate(self.daftar_barang):
            if (
                barang.get_kode_barang().upper() == kode_barang.upper()
                and barang.get_pemilik().get_id_pengguna() == pemilik.get_id_pengguna()
            ):
                pemilik.hapus_barang(kode_barang)
                self.daftar_barang.pop(i)
                return True
        return False

    def buat_jual_beli(
        self,
        pengaju: Mahasiswa,
        kode_barang: str,
        nominal_tawaran: float,
        lokasi_cod: str,
    ) -> TransaksiJualBeli:
        barang = self.cari_barang_by_kode(kode_barang)
        if barang is None:
            raise TransaksiTidakValidError(
                f"Barang dengan kode '{kode_barang}' tidak ditemukan."
            )
        kode_trx = self._buat_kode_transaksi()
        trx = TransaksiJualBeli(kode_trx, pengaju, barang, nominal_tawaran, lokasi_cod)
        self.daftar_transaksi.append(trx)
        return trx

    def buat_barter(
        self,
        pengaju: Mahasiswa,
        kode_barang_diminta: str,
        kode_barang_tawaran: str,
        tambahan_uang: float = 0.0,
    ) -> TransaksiBarter:
        barang_utama = self.cari_barang_by_kode(kode_barang_diminta)
        barang_tawaran = self.cari_barang_by_kode(kode_barang_tawaran)
        if barang_utama is None:
            raise TransaksiTidakValidError(
                f"Barang diminta '{kode_barang_diminta}' tidak ditemukan."
            )
        if barang_tawaran is None:
            raise TransaksiTidakValidError(
                f"Barang tawaran '{kode_barang_tawaran}' tidak ditemukan."
            )
        kode_trx = self._buat_kode_transaksi()
        trx = TransaksiBarter(
            kode_trx, pengaju, barang_utama, barang_tawaran, tambahan_uang
        )
        self.daftar_transaksi.append(trx)
        return trx

    def tawaran_masuk(self, mahasiswa: Mahasiswa) -> list[Transaksi]:
        return [
            t
            for t in self.daftar_transaksi
            if t.get_pemilik_barang().get_id_pengguna() == mahasiswa.get_id_pengguna()
            and t.get_status() == "Menunggu"
        ]

    def riwayat_mahasiswa(self, mahasiswa: Mahasiswa) -> list[Transaksi]:
        uid = mahasiswa.get_id_pengguna()
        return [
            t
            for t in self.daftar_transaksi
            if t.get_pengaju().get_id_pengguna() == uid
            or t.get_pemilik_barang().get_id_pengguna() == uid
        ]

    def konfirmasi_transaksi(
        self, pemilik: Mahasiswa, kode_transaksi: str, setujui: bool
    ) -> Transaksi:
        for trx in self.daftar_transaksi:
            if trx.get_kode_transaksi().upper() == kode_transaksi.upper():
                if trx.get_pemilik_barang().get_id_pengguna() != pemilik.get_id_pengguna():
                    raise TransaksiTidakValidError(
                        "Anda tidak berhak mengonfirmasi transaksi ini."
                    )
                if setujui:
                    trx.setujui()
                else:
                    trx.tolak()
                return trx
        raise TransaksiTidakValidError(
            f"Transaksi dengan kode '{kode_transaksi}' tidak ditemukan."
        )
