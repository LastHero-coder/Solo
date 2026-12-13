from django.contrib import admin
from .models import Category, Brand, Product, Order, OrderItem

# --- НАСТРОЙКА ЗАГОЛОВКОВ АДМИНКИ ---
admin.site.site_header = "Панель управления Solo Shop 🎸"
admin.site.site_title = "Solo Shop Admin"
admin.site.index_title = "Добро пожаловать в управление магазином"

# --- КАТЕГОРИИ И БРЕНДЫ ---
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name',)

@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)

# --- ТОВАРЫ ---
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'brand', 'price', 'available')
    list_filter = ('category', 'brand', 'available')
    list_editable = ('price', 'available') # Можно менять цену и наличие прямо в списке!
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name', 'brand__name')

# --- ЗАКАЗЫ ---
# Позволяет видеть товары внутри заказа прямо на странице заказа
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    raw_id_fields = ['product']

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'first_name', 'last_name', 'email', 'city', 'paid', 'created')
    list_filter = ('paid', 'created', 'city')
    list_editable = ('paid',) # Можно отмечать оплату прямо из списка
    search_fields = ('first_name', 'last_name', 'email')
    inlines = [OrderItemInline] # Выводим товары внутри заказа