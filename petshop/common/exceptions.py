# OOP: PEWARISAN - induk semua error bisnis (CheckoutError, InvalidTransition,
# InsufficientStock mewarisi ini) sehingga view cukup `except PetshopError`.
class PetshopError(Exception):
    pass


# OOP: PEWARISAN - kode yang tidak ada di registry (jenis pembayaran, peran,
# jenis mutasi stok). Juga ValueError supaya kode lama yang menangkap
# ValueError tetap jalan.
class UnknownCode(PetshopError, ValueError):
    def __init__(self, registry_name, code):
        self.registry_name = registry_name
        self.code = code
        super().__init__(f"{registry_name} '{code}' tidak dikenal.")
