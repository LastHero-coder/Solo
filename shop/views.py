from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Product, Category, Brand, Favorite
from .cart import Cart  # <-- Импорт корзины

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

    # Получаем ID товаров, которые пользователь уже добавил в избранное
    if request.user.is_authenticated:
        favorite_product_ids = list(Favorite.objects.filter(user=request.user).values_list('product_id', flat=True))
    else:
        favorite_product_ids = []

    return render(request, 'shop/product/list.html', {
        'page_obj': page_obj,
        'categories': categories,
        'brands': brands,
        'query': query,
        'selected_category': category_slug,
        'selected_brand': brand_id,
        'favorite_product_ids': favorite_product_ids,
    })

# --- КАРТОЧКА ТОВАРА ---
def product_detail(request, id, slug):
    product = get_object_or_404(Product, id=id, slug=slug, available=True)
    return render(request, 'shop/product/detail.html', {'product': product})

# --- ИЗБРАННОЕ ---
@login_required
def toggle_favorite(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    favorite, created = Favorite.objects.get_or_create(user=request.user, product=product)
    
    if not created:
        favorite.delete()
        messages.info(request, f'Товар "{product.name}" удален из избранного')
    else:
        messages.success(request, f'Товар "{product.name}" добавлен в избранное')
        
    return redirect(request.META.get('HTTP_REFERER', 'shop:product_list'))

@login_required
def favorite_list(request):
    favorites = Favorite.objects.filter(user=request.user).select_related('product')
    return render(request, 'shop/favorite_list.html', {'favorites': favorites})

# --- КОРЗИНА ---
def cart_detail(request):
    cart = Cart(request)
    return render(request, 'shop/cart_detail.html', {'cart': cart})

def cart_add(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    quantity = int(request.POST.get('quantity', 1))
    cart.add(product=product, quantity=quantity)
    messages.success(request, f'Товар "{product.name}" добавлен в корзину!')
    return redirect('shop:cart_detail')

def cart_remove(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    messages.info(request, f'Товар "{product.name}" удален из корзины.')
    return redirect('shop:cart_detail')