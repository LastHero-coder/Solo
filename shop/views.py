from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Product, Category, Brand, Favorite, Order, OrderItem
from .cart import Cart
from .forms import OrderCreateForm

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

    paginator = Paginator(products, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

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

def product_detail(request, id, slug):
    product = get_object_or_404(Product, id=id, slug=slug, available=True)
    return render(request, 'shop/product/detail.html', {'product': product})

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

# --- ОФОРМЛЕНИЕ ЗАКАЗА ---
def order_create(request):
    cart = Cart(request)
    if len(cart) == 0:
        messages.warning(request, 'Ваша корзина пуста, добавьте товары перед оформлением.')
        return redirect('shop:product_list')

    if request.method == 'POST':
        form = OrderCreateForm(request.POST)
        if form.is_valid():
            order = form.save()
            for item in cart:
                OrderItem.objects.create(
                    order=order,
                    product=item['product'],
                    price=item['price'],
                    quantity=item['quantity']
                )
            # Очищаем корзину после успешного заказа
            cart.session['cart'] = {}
            cart.save()
            return render(request, 'shop/order/created.html', {'order': order})
    else:
        # Если пользователь авторизован, предзаполняем форму его данными
        initial_data = {}
        if request.user.is_authenticated:
            initial_data = {
                'first_name': request.user.first_name,
                'last_name': request.user.last_name,
                'email': request.user.email,
            }
        form = OrderCreateForm(initial=initial_data)

    return render(request, 'shop/order/create.html', {'cart': cart, 'form': form})

@login_required
def order_history(request):
    orders = Order.objects.filter(email=request.user.email).order_by('-created')
    return render(request, 'shop/order/history.html', {'orders': orders})