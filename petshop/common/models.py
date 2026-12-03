from typing import TypeVar
from django.db import models
from common.exceptions import UnknownCode

T = TypeVar("T")

# OOP: ABSTRAKSI + PEWARISAN - model abstrak (tanpa tabel sendiri) yang
# diwarisi model lain untuk mendapat created_at & updated_at.
class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

# GENERIC + REGISTRY PATTERN - satu kelas pencari objek berdasarkan kode yang
# dipakai untuk pembayaran, peran, dan mutasi stok. `Registry[Payment]` berarti
# isinya objek Payment; kode yang tidak dikenal melempar UnknownCode.
class Registry(dict[str, T]):
    def __init__(self, name, items=()):
        super().__init__(items)
        self.name = name

    @classmethod
    def of(cls, name, *classes):
        """Buat registry dari kelas-kelas yang punya atribut `code`."""
        return cls(name, ((c.code, c()) for c in classes))

    def __missing__(self, code):
        raise UnknownCode(self.name, code)

