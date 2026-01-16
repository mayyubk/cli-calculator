"""Expression parsing for CLI Calculator."""

import re

from cli_calculator.types import Expression
from cli_calculator.validators import validate_number, validate_operator
from cli_calculator.exceptions import ValidationError

# Regex pattern to match: optional negative number, operator, number
EXPRESSION_PATTERN = re.compile(
    r"^\s*(-?\d+\.?\d*)\s*([+\-*/])\s*(-?\d+\.?\d*)\s*$"
)


def parse_expression(input_str: str) -> Expression:
    """Parse a calculation expression string.

    Args:
        input_str: Raw input string (e.g., "5 + 3")

    Returns:
        Expression object with parsed components

    Raises:
        ValidationError: If the expression is invalid
    """
    if not input_str or not input_str.strip():
        raise ValidationError("Error: Please enter an expression")

    # Try regex pattern first
    match = EXPRESSION_PATTERN.match(input_str)
    if match:
        left_str, op_str, right_str = match.groups()
        left = validate_number(left_str)
        operator = validate_operator(op_str)
        right = validate_number(right_str)

        return Expression(
            raw_input=input_str,
            left_operand=left,
            operator=operator,
            right_operand=right,
        )

    # Fallback: try splitting by operator
    for op in ["+", "-", "*", "/"]:
        # Handle negative numbers at start
        if input_str.strip().startswith("-"):
            # Skip the first character if negative
            rest = input_str.strip()[1:]
            if op in rest:
                idx = rest.index(op)
                left_str = "-" + rest[:idx]
                right_str = rest[idx + 1 :]
                try:
                    left = validate_number(left_str)
                    operator = validate_operator(op)
                    right = validate_number(right_str)
                    return Expression(
                        raw_input=input_str,
                        left_operand=left,
                        operator=operator,
                        right_operand=right,
                    )
                except ValidationError:
                    continue
        elif op in input_str:
            parts = input_str.split(op, 1)
            if len(parts) == 2:
                try:
                    left = validate_number(parts[0])
                    operator = validate_operator(op)
                    right = validate_number(parts[1])
                    return Expression(
                        raw_input=input_str,
                        left_operand=left,
                        operator=operator,
                        right_operand=right,
                    )
                except ValidationError:
                    continue

    raise ValidationError(
        "Error: Invalid expression format. Use: number operator number"
    )
