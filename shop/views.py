from django.shortcuts import render
from .models import Product, Category

def product_list(request):
    products = Product.objects.filter(available=True)
    categories = Category.objects.all()
    return render(request, 'shop/product/list.html', {
        'products': products,
        'categories': categories
    })