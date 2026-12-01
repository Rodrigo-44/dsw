from django.urls import path, re_path, register_converter
from django.utils.translation import gettext_lazy as _

from . import converters, views

app_name = 'posts'
register_converter(converters.PostConverter, 'post')


urlpatterns = [
    path('', views.post_list, name='post-list'),
    path(_('add/'), views.add_post, name='add-post'),
    path('<post:post>/', views.post_detail, name='post-detail'),
    path('<post:post>/delete/', views.delete_post, name='delete-post'),
    path('<post:post>/comments/add/', views.add_comment, name='add-comment'),
    re_path(
        r'^filter/(?P<post_category>[A-Z]{3})/$',
        views.posts_by_category,
        name='posts-by-category',
    ),
]
