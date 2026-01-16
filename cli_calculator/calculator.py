"""Core calculator operations."""

from cli_calculator.types import Operator
from cli_calculator.exceptions import DivisionByZeroError


def add(a: float, b: float) -> float:
    """Add two numbers.

    Args:
        a: First operand
        b: Second operand

    Returns:
        Sum of a and b
    """
    return a + b


def subtract(a: float, b: float) -> float:
    """Subtract two numbers.

    Args:
        a: First operand
        b: Second operand

    Returns:
        Difference of a and b
    """
    return a - b


def multiply(a: float, b: float) -> float:
    """Multiply two numbers.

    Args:
        a: First operand
        b: Second operand

    Returns:
        Product of a and b
    """
    return a * b


def divide(a: float, b: float) -> float:
    """Divide two numbers.

    Args:
        a: Dividend
        b: Divisor

    Returns:
        Quotient of a divided by b

    Raises:
        DivisionByZeroError: If divisor is zero
    """
    if b == 0:
        raise DivisionByZeroError()
    return a / b


def calculate(left: float, op: Operator, right: float) -> float:
    """Perform calculation based on operator.

    Args:
        left: Left operand
        op: Operator (+, -, *, /)
        right: Right operand

    Returns:
        Result of the calculation
    """
    operations = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide,
    }
    return operations[op](left, right)
