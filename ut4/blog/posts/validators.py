from django.core.exceptions import ValidationError


def validate_title(value: str):

    if not value.istitle():
        raise ValidationError(f'{value} is not in title format')


def validate_chars(value: str):
    MAX_CHARS = 150
    if len(value) > MAX_CHARS:
        raise ValidationError(f'{value} is to long')
