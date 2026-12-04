from django.conf import settings
from django.conf.urls.i18n import i18n_patterns
from django.conf.urls.static import static
from django.contrib import admin
from django.shortcuts import render
from django.urls import include, path

handler404 = 'shared.views.custom_404'

# urlpatterns = [
#     path('', include('accounts.urls')),
#     path('admin/', admin.site.urls),
#     path('posts/', include('posts.urls')),
# ] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

urlpatterns = (
    # URLs with no i18n changes
    [
        path('i18n/', include('django.conf.urls.i18n')),
        path('__reload__/', include('django_browser_reload.urls')),
        path('django-rq/', include('django_rq.urls')),
    ]
    # URLs with i18n prefix: en/es
    + i18n_patterns(
        path('', include('accounts.urls')),
        path('', lambda r: render(r, 'index.html'), name='index'),
        path('admin/', admin.site.urls),
        path('posts/', include('posts.urls')),
    )
    + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
)
