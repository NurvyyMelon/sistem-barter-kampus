"""Definisi class Barang yang diperjualbelikan atau dibarterkan antar mahasiswa."""

from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from pengguna import Mahasiswa


class Barang:
    """Menyimpan informasi barang milik mahasiswa beserta status ketersediaannya."""

    total_barang: int = 0

    def __init__(
        self,
        kode_barang: str,
        nama_barang: str,
        kategori: str,
        harga_taksiran: float,
        pemilik: Mahasiswa,
        kondisi: str = "Baik",
        bisa_barter: bool = True,
    ) -> None:
        self.__kode_barang = kode_barang
        self.__nama_barang = nama_barang
        self.__kategori = kategori
        self.__kondisi = kondisi
        self.__harga_taksiran = 0.0
        self.set_harga_taksiran(harga_taksiran)
        self.__bisa_barter = bisa_barter
        self.__tersedia = True
        self.__pemilik = pemilik
        Barang.total_barang += 1

    def get_kode_barang(self) -> str:
        return self.__kode_barang

    def get_nama_barang(self) -> str:
        return self.__nama_barang

    def set_nama_barang(self, nama_baru: str) -> None:
        if not nama_baru or not nama_baru.strip():
            raise ValueError("Nama barang tidak boleh kosong.")
        self.__nama_barang = nama_baru.strip()

    def get_kategori(self) -> str:
        return self.__kategori

    def get_kondisi(self) -> str:
        return self.__kondisi

    def set_kondisi(self, kondisi_baru: str) -> None:
        if not kondisi_baru or not kondisi_baru.strip():
            raise ValueError("Kondisi barang tidak boleh kosong.")
        self.__kondisi = kondisi_baru.strip()

    def get_harga_taksiran(self) -> float:
        return self.__harga_taksiran

    def set_harga_taksiran(self, harga: float) -> None:
        if harga <= 0:
            raise ValueError("Harga taksiran barang harus lebih dari 0.")
        self.__harga_taksiran = float(harga)

    def is_bisa_barter(self) -> bool:
        return self.__bisa_barter

    def set_bisa_barter(self, bisa_barter: bool) -> None:
        self.__bisa_barter = bool(bisa_barter)

    def is_tersedia(self) -> bool:
        return self.__tersedia

    def set_tersedia(self, status: bool) -> None:
        self.__tersedia = bool(status)

    def get_pemilik(self) -> Mahasiswa:
        return self.__pemilik

    def info(self) -> str:
        status = "Tersedia" if self.__tersedia else "Terjual/Ditukar"
        mode = "Jual & Barter" if self.__bisa_barter else "Hanya Jual"
        return (
            f"[{self.__kode_barang}] {self.__nama_barang} | Kategori: {self.__kategori} | "
            f"Kondisi: {self.__kondisi} | Taksiran: Rp{self.__harga_taksiran:,.0f} | "
            f"Mode: {mode} | Pemilik: {self.__pemilik.get_nama()} | Status: {status}"
        )

    @classmethod
    def get_total_barang(cls) -> int:
        return cls.total_barang
