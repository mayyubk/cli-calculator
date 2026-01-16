"""Type definitions for CLI Calculator."""

from typing import Literal, NamedTuple

# Supported operators
Operator = Literal["+", "-", "*", "/"]


class Expression(NamedTuple):
    """Represents a parsed calculation expression."""

    raw_input: str
    left_operand: float
    operator: Operator
    right_operand: float


class Result(NamedTuple):
    """Represents the result of a calculation."""

    value: float
    display: str
