from .models import Product

def get_products_by_category(category_slug):
    return (
        Product.objects
        .filter(category__slug=category_slug, is_published=True)
        .select_related('category')
        .order_by('-created_at')
    )