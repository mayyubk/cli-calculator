"""Input validation for CLI Calculator."""

from cli_calculator.types import Operator
from cli_calculator.exceptions import ValidationError

VALID_OPERATORS: set[str] = {"+", "-", "*", "/"}


def validate_number(value: str) -> float:
    """Validate and convert a string to a number.

    Args:
        value: String representation of a number

    Returns:
        The numeric value as a float

    Raises:
        ValidationError: If the value is not a valid number
    """
    value = value.strip()
    if not value:
        raise ValidationError("Error: Please enter a number")

    try:
        return float(value)
    except ValueError:
        raise ValidationError(f"Error: Invalid input - '{value}' is not a number")


def validate_operator(op: str) -> Operator:
    """Validate an operator string.

    Args:
        op: Operator string to validate

    Returns:
        The validated operator

    Raises:
        ValidationError: If the operator is not valid
    """
    op = op.strip()
    if not op:
        raise ValidationError("Error: Please enter an operator")

    if op not in VALID_OPERATORS:
        raise ValidationError(
            f"Error: Invalid operator '{op}'. Use +, -, *, or /"
        )

    # Type narrowing for mypy
    return op  # type: ignore[return-value]
