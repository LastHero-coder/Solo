from django.test import TestCase
from django.urls import reverse
from .models import Category, Brand, Product

class ShopTests(TestCase):
    
    def setUp(self):
        # Этот метод запускается перед каждым тестом.
        # Здесь мы создаем тестовые данные (они не попадут в основную базу).
        self.category = Category.objects.create(name='Гитары', slug='gitary')
        self.brand = Brand.objects.create(name='Fender')
        
        self.product1 = Product.objects.create(
            category=self.category, brand=self.brand, name='Fender Stratocaster', 
            slug='fender-stratocaster', price=1500.00, available=True
        )
        self.product2 = Product.objects.create(
            category=self.category, brand=self.brand, name='Yamaha Piano', 
            slug='yamaha-piano', price=2000.00, available=True
        )

    def test_product_list_view(self):
        # Проверяем, что главная страница открывается (код 200)
        response = self.client.get(reverse('shop:product_list'))
        self.assertEqual(response.status_code, 200)
        # Проверяем, что на странице есть наши товары
        self.assertContains(response, 'Fender Stratocaster')
        self.assertContains(response, 'Yamaha Piano')

    def test_search_functionality(self):
        # Проверяем работу поиска (ищем "Fender")
        response = self.client.get(reverse('shop:product_list'), {'q': 'Fender'})
        self.assertEqual(response.status_code, 200)
        # Должен найтись Fender, но НЕ должно быть Yamaha
        self.assertContains(response, 'Fender Stratocaster')
        self.assertNotContains(response, 'Yamaha Piano')

    def test_cart_add(self):
        # Проверяем, что товар добавляется в корзину
        response = self.client.post(reverse('shop:cart_add', args=[self.product1.id]))
        # Должен быть редирект на страницу корзины
        self.assertEqual(response.status_code, 302)
        
        # Проверяем, что в сессии (корзине) появился наш товар
        cart = self.client.session.get('cart')
        self.assertIn(str(self.product1.id), cart)