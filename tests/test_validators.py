"""Tests for input validation."""

import pytest

from cli_calculator.validators import validate_number, validate_operator
from cli_calculator.exceptions import ValidationError


class TestValidateNumber:
    """Tests for validate_number function."""

    def test_validate_number_valid_integer(self) -> None:
        """Test validating a valid integer string."""
        assert validate_number("42") == 42.0

    def test_validate_number_valid_float(self) -> None:
        """Test validating a valid float string."""
        assert validate_number("3.14") == 3.14

    def test_validate_number_negative(self) -> None:
        """Test validating a negative number."""
        assert validate_number("-10") == -10.0

    def test_validate_number_invalid_string(self) -> None:
        """Test that invalid string raises ValidationError."""
        with pytest.raises(ValidationError) as exc_info:
            validate_number("abc")
        assert "not a number" in str(exc_info.value).lower()

    def test_validate_number_empty_string(self) -> None:
        """Test that empty string raises ValidationError."""
        with pytest.raises(ValidationError):
            validate_number("")

    def test_validate_number_with_spaces(self) -> None:
        """Test validating number with surrounding spaces."""
        assert validate_number("  42  ") == 42.0


class TestValidateOperator:
    """Tests for validate_operator function."""

    def test_validate_operator_valid_plus(self) -> None:
        """Test validating plus operator."""
        assert validate_operator("+") == "+"

    def test_validate_operator_valid_minus(self) -> None:
        """Test validating minus operator."""
        assert validate_operator("-") == "-"

    def test_validate_operator_valid_multiply(self) -> None:
        """Test validating multiply operator."""
        assert validate_operator("*") == "*"

    def test_validate_operator_valid_divide(self) -> None:
        """Test validating divide operator."""
        assert validate_operator("/") == "/"

    def test_validate_operator_invalid(self) -> None:
        """Test that invalid operator raises ValidationError."""
        with pytest.raises(ValidationError) as exc_info:
            validate_operator("@")
        assert "invalid operator" in str(exc_info.value).lower()

    def test_validate_operator_empty(self) -> None:
        """Test that empty operator raises ValidationError."""
        with pytest.raises(ValidationError):
            validate_operator("")
