from django.core.exceptions import ValidationError
from django.utils.translation import gettext as _


def validate_password(value):
    """
    Validate that a password is alphanumeric.
    """
    if not any(char.isdigit() for char in value):
        raise ValidationError(
            _("The password must contain at least one digit."),
            code='password_no_digit',
        )
    if not any(char.isalpha() for char in value):
        raise ValidationError(
            _("The password must contain at least one letter."),
            code='password_no_letter',
        )
