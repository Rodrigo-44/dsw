from django import template
from django.utils.html import format_html

register = template.Library()


@register.simple_tag(takes_context=True)
def last_login(context, color='lightsteelblue') -> str:
    request = context['request']
    try:
        content = request.user.last_login.strftime('%d/%m/%Y %H:%M:%S')
    except AttributeError:
        color = 'tomato'
        content = 'No login'
    return format_html(
        '<span class="badge" style="background-color: {}">{}</span>',
        color,
        content,
    )
