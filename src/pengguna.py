from abc import ABC, abstractmethod


class Pengguna(ABC):
    """Class induk abstrak untuk seluruh akun pada sistem."""

    def __init__(self, id_pengguna: str, nama: str, password: str) -> None:
        self.__id_pengguna = id_pengguna
        self.__nama = nama
        self.__password = ""
        self.set_password(password)

    def get_id_pengguna(self) -> str:
        return self.__id_pengguna

    def get_nama(self) -> str:
        return self.__nama

    def set_password(self, password_baru: str) -> None:
        if len(password_baru) < 6:
            raise ValueError("Password minimal terdiri dari 6 karakter.")
        self.__password = password_baru

    def login(self, id_pengguna: str, password: str) -> bool:
        return self.__id_pengguna == id_pengguna and self.__password == password

    @abstractmethod
    def tampilkan_menu(self) -> None:
        """Menampilkan daftar menu sesuai peran pengguna."""
        pass


class Admin(Pengguna):
    """Pengguna dengan hak akses moderasi barang dan pantauan transaksi."""

    def __init__(
        self, id_pengguna: str, nama: str, password: str, divisi: str = "Kemahasiswaan"
    ) -> None:
        super().__init__(id_pengguna, nama, password)
        self.__divisi = divisi

    def get_divisi(self) -> str:
        return self.__divisi

    def hapus_barang_pelanggaran(self, daftar_barang: list, kode_barang: str) -> bool:
        """Menghapus barang yang melanggar ketentuan kampus dari daftar utama."""
        for i, barang in enumerate(daftar_barang):
            if barang.get_kode_barang().upper() == kode_barang.upper():
                pemilik = barang.get_pemilik()
                pemilik.hapus_barang(barang.get_kode_barang())
                daftar_barang.pop(i)
                return True
        return False

    def lihat_semua_transaksi(self, daftar_transaksi: list) -> str:
        """Menyusun ringkasan seluruh transaksi yang tercatat di sistem."""
        if not daftar_transaksi:
            return "Belum ada transaksi yang tercatat."
        baris = ["=== DAFTAR SELURUH TRANSAKSI KAMPUS ==="]
        for trx in daftar_transaksi:
            baris.append(trx.info_transaksi())
        return "\n".join(baris)

    def tampilkan_menu(self) -> None:
        print(f"\n=== MENU ADMIN ({self.get_nama()} - {self.__divisi}) ===")
        print("1. Lihat Semua Daftar Barang")
        print("2. Hapus Barang yang Melanggar Aturan")
        print("3. Lihat Daftar Pengguna")
        print("4. Lihat Laporan Semua Transaksi")
        print("0. Logout")


class Mahasiswa(Pengguna):
    """Pengguna mahasiswa yang dapat menawarkan, mencari, membeli, dan barter barang."""

    def __init__(
        self,
        id_pengguna: str,
        nama: str,
        password: str,
        nim: str,
        prodi: str,
    ) -> None:
        super().__init__(id_pengguna, nama, password)
        self.__nim = nim
        self.__prodi = prodi
        self.__daftar_barang: list = []

    def get_nim(self) -> str:
        return self.__nim

    def get_prodi(self) -> str:
        return self.__prodi

    def get_daftar_barang(self) -> list:
        return list(self.__daftar_barang)

    def tambah_barang(self, barang) -> None:
        self.__daftar_barang.append(barang)

    def hapus_barang(self, kode_barang: str) -> bool:
        for i, barang in enumerate(self.__daftar_barang):
            if barang.get_kode_barang().upper() == kode_barang.upper():
                self.__daftar_barang.pop(i)
                return True
        return False

    def cari_barang(
        self, daftar_barang: list, kata_kunci: str, kategori: str | None = None
    ) -> list:
        """Mencari barang tersedia berdasarkan kata kunci dan kategori opsional."""
        kata = kata_kunci.strip().lower()
        kat = kategori.strip().lower() if kategori else None
        hasil = []
        for barang in daftar_barang:
            if not barang.is_tersedia():
                continue
            cocok_nama = kata in barang.get_nama_barang().lower() if kata else True
            cocok_kategori = (
                kat == barang.get_kategori().lower() if kat else True
            )
            if cocok_nama and cocok_kategori:
                hasil.append(barang)
        return hasil

    def tampilkan_menu(self) -> None:
        print(f"\n=== MENU MAHASISWA ({self.get_nama()} | NIM: {self.__nim}) ===")
        print("1. Lihat Semua Barang Tersedia")
        print("2. Cari Barang (Nama / Kategori)")
        print("3. Kelola Barang Milik Sendiri")
        print("4. Ajukan Transaksi Jual Beli")
        print("5. Ajukan Transaksi Barter")
        print("6. Konfirmasi Tawaran Masuk")
        print("7. Lihat Riwayat Transaksi Saya")
        print("0. Logout")