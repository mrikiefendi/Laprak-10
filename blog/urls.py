from django.urls import path

from . import views

# ---------------------------------------------------------------------
# [LANGKAH 6A] DAFTAR ROUTE URL APLIKASI BLOG
# Fungsi : Memetakan URL '/', '/post/<id>/', dan '/about/' ke views.py
# Aksi   : Tempel (paste) kode Langkah 6A tepat di bawah garis ini:
# ---------------------------------------------------------------------
urlpatterns = [
    path("", views.product_list, name="home"),
    path("product/<slug:slug>/", views.product_detail, name="product_detail"),
    path("about/", views.about, name="about"),
]
