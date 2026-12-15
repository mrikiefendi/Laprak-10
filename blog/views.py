from .models import product

from django.shortcuts import get_object_or_404, render

# ---------------------------------------------------------------------
# [LANGKAH 5] VIEWS DJANGO ORM (LIST + SEARCH + FILTER + DETAIL + ABOUT)
# Fungsi : Mengambil artikel dari SQLite memakai ORM & mengirim ke HTML
# Aksi   : Tempel (paste) kode Langkah 5 tepat di bawah garis ini:
# ---------------------------------------------------------------------
def product_list(request):
    search_query = request.GET.get("q", "").strip()
    sort_order = request.GET.get("sort", "name")  # Default sorting by name
    ordering = {"name": "name", "price": "price", "-price": "-price"}

    products = product.objects.all()
    if search_query:
        products = products.filter(name__icontains=search_query)

    products = products.order_by(ordering.get(sort_order, "name"))
    total = products.count()

    return render(
        request,
        "blog/product_list.html",
        {
            "products": products,
            "search_query": search_query,
            "sort_order": sort_order if sort_order in ordering else "name",
            "total": total,
        },
    )

def product_detail(request, slug):
    pproduct = get_object_or_404(product, slug=slug)
    orders = pproduct.orders.all()  # Get all orders related to this product
    return render(
        request,
        "blog/product_detail.html",
        {"product": pproduct, "orders": orders},
    )

def about(request):
    return render(request, "blog/about.html")
