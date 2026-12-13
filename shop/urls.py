from django.urls import path
from . import views

app_name = 'shop'

urlpatterns = [
    # Главная страница и карточка товара
    path('', views.product_list, name='product_list'),
    path('<int:id>/<slug:slug>/', views.product_detail, name='product_detail'),
    
    # Новые пути для Избранного:
    path('favorites/', views.favorite_list, name='favorite_list'),
    path('favorite/toggle/<int:product_id>/', views.toggle_favorite, name='toggle_favorite'),
]