from django.shortcuts import render,get_object_or_404
from django.http import HttpResponse
from .models import Product, Category
from django.views.generic import ListView, DetailView, TemplateView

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

class ProductListView(ListView):
    """Главная страница — список товаров."""
    model = Product
    template_name = 'catalog/product_list.html'
    context_object_name = 'products'

    def get_queryset(self):
        return Product.objects.select_related('category').all()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()
        context['total_products'] = Product.objects.count()
        return context

class ProductDetailView(DetailView):
    """Страница с подробной информацией о товаре."""
    model = Product
    template_name = 'catalog/product_detail.html'
    context_object_name = 'product'

    def get_queryset(self):
        return Product.objects.select_related('category')

