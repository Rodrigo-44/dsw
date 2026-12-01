import string
from abc import ABC

from django.core.exceptions import ValidationError


class ItemInPassword(ABC):
    def check_item(self, password, target_items):
        return any(char in target_items for char in password)


class PasswordMinimumLengthValidator:
    PASSWORD_MIN_LENGTH = 16

    def __init__(self, min_length=PASSWORD_MIN_LENGTH):
        self.min_length = min_length

    def validate(self, password, user=None):
        if len(password) < self.min_length:
            raise ValidationError(f'Password must contain at least {self.min_length} chars.')


class LetterInPasswordValidator(ItemInPassword):
    def __init__(self, letters=string.ascii_letters):
        self.letters = letters

    def validate(self, password, user=None):
        if not self.check_item(password, self.letters):
            raise ValidationError('Password must contain at least one letter.')


class DigitInPasswordValidator(ItemInPassword):
    def __init__(self, digits=string.digits):
        self.digits = digits

    def validate(self, password, user=None):
        if not self.check_item(password, self.digits):
            raise ValidationError('Password must contain at least one digit.')


class SymbolInPasswordValidator(ItemInPassword):
    PASSWORD_SYMBOLS = r'!@#$%^&*()-_=+"[]{};:,.?'

    def __init__(self, symbols=PASSWORD_SYMBOLS):
        self.symbols = symbols

    def validate(self, password, user=None):
        if not self.check_item(password, self.symbols):
            raise ValidationError(
                f'Password must contain at least one of these symbols: {self.symbols}'
            )


class SecretWordValidator(ItemInPassword):
    # Comprueba que el password contenga una palabra secreta
    SECRET_WORD = ['pelu', 'carlos', 'pablinssss', 'foo']

    def __init__(self, symbols=SECRET_WORD):
        self.symbols = symbols

    def validate(self, password, user=None):

        if not self.check_item(password, self.symbols):
            raise ValidationError(
                f'Password must contain at least one of these symbols: {self.symbols}'
            )
