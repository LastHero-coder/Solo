from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from .models import Product, Category, Brand

def product_list(request):
    products = Product.objects.filter(available=True)
    categories = Category.objects.all()
    brands = Brand.objects.all()

    query = request.GET.get('q')
    category_slug = request.GET.get('category')
    brand_id = request.GET.get('brand')

    if query:
        products = products.filter(name__icontains=query)
    if category_slug:
        products = products.filter(category__slug=category_slug)
    if brand_id:
        products = products.filter(brand_id=brand_id)

    # --- ПАГИНАЦИЯ ---
    paginator = Paginator(products, 6) # 6 товаров на страницу
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'shop/product/list.html', {
        'page_obj': page_obj, # Передаем объект страницы вместо просто products
        'categories': categories,
        'brands': brands,
        'query': query,
        'selected_category': category_slug,
        'selected_brand': brand_id,
    })

# --- КАРТОЧКА ТОВАРА ---
def product_detail(request, id, slug):
    product = get_object_or_404(Product, id=id, slug=slug, available=True)
    return render(request, 'shop/product/detail.html', {'product': product})