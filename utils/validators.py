

from decimal import Decimal, InvalidOperation


def validate_non_empty_text(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("This field cannot be empty.")

    return value.strip()


def validate_positive_decimal(value):
    try:
        amount = Decimal(str(value))

    except (InvalidOperation, ValueError):
        raise ValueError("Enter a valid number.")

    if not amount.is_finite() or amount <= 0:
        raise ValueError("The amount must be greater than zero.")

    return amount

def validate_non_negative_decimal(value):

    try:
        amount = Decimal(str(value))

    except (InvalidOperation, ValueError):

        raise ValueError("Enter a valid number.")

    if not amount.is_finite() or amount < 0:
        raise ValueError("The amount cannot be negative.")

    return amount

def validate_choice(value, choices):
    cleaned_value = str(value).strip().upper()

    if cleaned_value not in choices:
        raise ValueError(
            f"Choose one of the following: {','.join(choices)}"
        )

    return cleaned_value