"""Custom exception untuk validasi transaksi barter dan jual beli."""


class TransaksiTidakValidError(Exception):
    """Muncul saat syarat transaksi tidak terpenuhi."""

    pass
