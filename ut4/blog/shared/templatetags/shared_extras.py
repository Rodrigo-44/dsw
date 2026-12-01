from django import template
from django.utils.html import format_html

register = template.Library()


@register.simple_tag
def icon(icon_id: str) -> str:
    return format_html('<i class="icon-{}"></i>', icon_id)
