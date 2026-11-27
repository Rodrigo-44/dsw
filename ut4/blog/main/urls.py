from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.shortcuts import render
from django.urls import include, path

handler404 = 'shared.views.custom_404'

urlpatterns = [
    path('', include('accounts.urls')),
    path('', lambda r: render(r, 'index.html'), name='index'),
    path('admin/', admin.site.urls),
    path('posts/', include('posts.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
