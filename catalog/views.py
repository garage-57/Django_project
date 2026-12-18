from django.shortcuts import render,get_object_or_404
from django.http import HttpResponse
from .models import Product,Category

def home(request):
    return render(request, 'catalog/home.html')

def contacts(request):
    if request.method == "POST":
        name = request.POST.get("name")
        message = request.POST.get("message")
        return HttpResponse(f"Спасибо, {name}: Cooбщение получeно.")
    return render(request, 'catalog/contacts.html')

def home_item(request, item_id):
    return render(request, 'home.item.html', {'item_id': item_id})


def product_list(request):
    products = Product.objects.select_related('category').all()
    categories = Category.objects.all()
    return render(request, 'catalog/product_list.html', {
        'products': products,
        'categories': categories,
    })


def product_detail(request, pk):
    product = get_object_or_404(
        Product.objects.select_related('category'),
        pk=pk,
    )
    return render(request, 'catalog/product_detail.html', {
        'product': product,
    })




