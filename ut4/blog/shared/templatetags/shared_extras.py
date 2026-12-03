from django import template
from django.utils.html import format_html
from django.utils.translation import get_language

register = template.Library()
register = template.Library()


@register.simple_tag
def icon(icon_id: str) -> str:
    return format_html('<i class="icon-{}"></i>', icon_id)


@register.inclusion_tag('includes/setlang.html')
def setlang():
    LANGUAGES = ('en', 'es')

    current_language = get_language()

    return {'languages': LANGUAGES, 'current_language': current_language}
