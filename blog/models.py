from typing import ClassVar

from django.core.validators import MinValueValidator
from django.db import models


# ---------------------------------------------------------------------
# [LANGKAH 2] MODEL TABEL CATEGORY & POST (RELASI FOREIGNKEY)
# Fungsi : Membuat cetakan tabel kategori & artikel di database SQLite
# Aksi   : Tempel (paste) kode Langkah 2 tepat di bawah garis ini:
# ---------------------------------------------------------------------
class product(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    price = models.DecimalField(
        "Harga (Rp)",
        max_digits=10,
        decimal_places=2,
        help_text="Masukkan harga produk dalam format desimal, misalnya 10000.00",
        )
    stock = models.PositiveIntegerField(default=0, help_text="Masukkan jumlah stok produk (angka positif)")
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering: ClassVar[list[str]] = ["name"]

    def __str__(self):
        return self.name

class order(models.Model):
    product = models.ForeignKey(
        product,
        on_delete=models.CASCADE,
        related_name="orders",
        help_text="Pilih produk yang dipesan",
    )
    quantity = models.PositiveIntegerField(validators=[MinValueValidator(1)], help_text="Masukkan jumlah produk yang dipesan (angka positif)")
    customer = models.CharField(max_length=150, help_text="Masukkan nama pelanggan")
    order_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering: ClassVar[list[str]] = ["-order_date"]

    def __str__(self):
        return f"{self.product.name} - {self.customer} ({self.quantity})"

    def total_price(self):
        return self.product.price * self.quantity
