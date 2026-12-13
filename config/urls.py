from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('shop.urls')),
    path('accounts/', include('django.contrib.auth.urls')), # <--- ДОБАВЬ ЭТУ СТРОКУ
    path('accounts/', include('accounts.urls')), # <--- И ЭТУ СТРОКУ (для регистрации)
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)