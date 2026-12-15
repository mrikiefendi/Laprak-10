from typing import ClassVar

from django.contrib import admin

from .models import order, product


# ---------------------------------------------------------------------
# [LANGKAH 4] CUSTOM DJANGO ADMIN (LIST DISPLAY, FILTER, SEARCH, SLUG)
# Fungsi : Memunculkan tabel Category & Post di /admin dengan tampilan custom
# Aksi   : Tempel (paste) kode Langkah 4 tepat di bawah garis ini:
# ---------------------------------------------------------------------
@admin.register(product)
class productAdmin(admin.ModelAdmin):
    list_display = ("name", "price", "stock", "created_at")
    list_filter = ("created_at",)
    search_fields = ("name", "description")
    prepopulated_fields: ClassVar[dict[str, tuple[str, ...]]] = {"slug": ("name",)}

@admin.register(order)
class orderAdmin(admin.ModelAdmin):
    list_display = ("product", "quantity", "customer", "order_date", "total_price")
    list_filter = ("order_date",)
    search_fields = ("product__name", "customer")
    readonly_fields = ("total_price",)

admin.site.site_header = 'Admin Katalog Produk'
admin.site.site_title = 'Katalog Produk'
admin.site.index_title = 'Kelola Produk & Pesanan'
