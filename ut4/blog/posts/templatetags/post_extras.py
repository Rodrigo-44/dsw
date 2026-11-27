from django import template
from django.utils.html import format_html

from posts.models import Post

register = template.Library()


@register.inclusion_tag('posts/includes/list.html')
def post_list(min_rank: int = 1):
    posts = Post.objects.filter(rank__gte=min_rank)
    return {'posts': posts}


@register.filter
def post_size(post: Post, metric: str = 'by-words') -> int:

    match metric:
        case 'by-words':
            size = len(post.content.split())
        case 'by-chars':
            size = len(post.content)
        case _:
            size = 0
    return size


@register.filter
def post_link(post: Post) -> str:
    return format_html(
        '<a href="{}">{}</a>',
        post.get_absolute_url(),
        post.title,
    )
