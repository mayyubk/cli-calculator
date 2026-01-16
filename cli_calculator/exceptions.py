"""Custom exceptions for CLI Calculator."""


class CalculatorError(Exception):
    """Base exception for calculator errors."""

    pass


class ValidationError(CalculatorError):
    """Raised when input validation fails."""

    pass


class DivisionByZeroError(CalculatorError):
    """Raised when attempting to divide by zero."""

    def __init__(self, message: str = "Division by zero is not allowed") -> None:
        super().__init__(message)
