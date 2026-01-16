"""Tests for calculator operations."""

import pytest

from cli_calculator.calculator import add, subtract, multiply, divide, calculate


class TestAddition:
    """Tests for add function."""

    def test_add_two_integers(self) -> None:
        """Test adding two positive integers."""
        assert add(5, 3) == 8

    def test_add_negative_numbers(self) -> None:
        """Test adding negative numbers."""
        assert add(-5, -3) == -8

    def test_add_mixed_signs(self) -> None:
        """Test adding numbers with mixed signs."""
        assert add(-5, 10) == 5


class TestSubtraction:
    """Tests for subtract function."""

    def test_subtract_two_integers(self) -> None:
        """Test subtracting two positive integers."""
        assert subtract(10, 4) == 6

    def test_subtract_negative_result(self) -> None:
        """Test subtraction resulting in negative."""
        assert subtract(3, 10) == -7


class TestMultiplication:
    """Tests for multiply function."""

    def test_multiply_two_integers(self) -> None:
        """Test multiplying two positive integers."""
        assert multiply(6, 7) == 42

    def test_multiply_by_zero(self) -> None:
        """Test multiplying by zero."""
        assert multiply(100, 0) == 0

    def test_multiply_negative_numbers(self) -> None:
        """Test multiplying negative numbers."""
        assert multiply(-3, -4) == 12


class TestDivision:
    """Tests for divide function."""

    def test_divide_two_integers(self) -> None:
        """Test dividing two integers evenly."""
        assert divide(15, 3) == 5

    def test_divide_with_remainder(self) -> None:
        """Test division with decimal result."""
        assert divide(10, 4) == 2.5


class TestDecimals:
    """Tests for decimal number support (US2)."""

    def test_add_decimals(self) -> None:
        """Test adding decimal numbers."""
        assert add(3.5, 2.5) == 6.0

    def test_multiply_decimal_and_integer(self) -> None:
        """Test multiplying decimal and integer."""
        assert multiply(3.14, 2) == 6.28

    def test_divide_with_decimal_result(self) -> None:
        """Test division producing decimal result."""
        assert divide(10, 4) == 2.5

    def test_subtract_decimals(self) -> None:
        """Test subtracting decimals."""
        assert subtract(5.5, 2.3) == pytest.approx(3.2)


class TestDivisionByZero:
    """Tests for division by zero protection (US4)."""

    def test_divide_by_zero_raises_error(self) -> None:
        """Test that dividing by zero raises DivisionByZeroError."""
        from cli_calculator.exceptions import DivisionByZeroError
        with pytest.raises(DivisionByZeroError) as exc_info:
            divide(10, 0)
        assert "division by zero" in str(exc_info.value).lower()

    def test_divide_by_zero_float(self) -> None:
        """Test that dividing by 0.0 raises DivisionByZeroError."""
        from cli_calculator.exceptions import DivisionByZeroError
        with pytest.raises(DivisionByZeroError):
            divide(5, 0.0)


class TestCalculate:
    """Tests for calculate dispatcher function."""

    def test_calculate_addition(self) -> None:
        """Test calculate with addition operator."""
        assert calculate(5, "+", 3) == 8

    def test_calculate_subtraction(self) -> None:
        """Test calculate with subtraction operator."""
        assert calculate(10, "-", 4) == 6

    def test_calculate_multiplication(self) -> None:
        """Test calculate with multiplication operator."""
        assert calculate(6, "*", 7) == 42

    def test_calculate_division(self) -> None:
        """Test calculate with division operator."""
        assert calculate(15, "/", 3) == 5


class TestFormatResult:
    """Tests for result formatting (US6)."""

    def test_format_result_integer(self) -> None:
        """Test formatting whole number as integer."""
        from cli_calculator.main import format_result
        assert format_result(8.0) == "8"
        assert format_result(42.0) == "42"

    def test_format_result_decimal(self) -> None:
        """Test formatting decimal number."""
        from cli_calculator.main import format_result
        assert format_result(2.5) == "2.5"
        assert format_result(3.14) == "3.14"

    def test_format_result_negative(self) -> None:
        """Test formatting negative numbers."""
        from cli_calculator.main import format_result
        assert format_result(-5.0) == "-5"
        assert format_result(-2.5) == "-2.5"
