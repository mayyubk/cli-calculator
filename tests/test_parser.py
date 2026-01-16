"""Tests for expression parsing."""

import pytest

from cli_calculator.parser import parse_expression
from cli_calculator.exceptions import ValidationError
from cli_calculator.types import Expression


class TestParseExpression:
    """Tests for parse_expression function."""

    def test_parse_valid_expression(self) -> None:
        """Test parsing a valid expression with spaces."""
        result = parse_expression("5 + 3")
        assert result.left_operand == 5.0
        assert result.operator == "+"
        assert result.right_operand == 3.0

    def test_parse_expression_with_spaces(self) -> None:
        """Test parsing expression with extra spaces."""
        result = parse_expression("  10   -   4  ")
        assert result.left_operand == 10.0
        assert result.operator == "-"
        assert result.right_operand == 4.0

    def test_parse_expression_no_spaces(self) -> None:
        """Test parsing expression without spaces."""
        result = parse_expression("6*7")
        assert result.left_operand == 6.0
        assert result.operator == "*"
        assert result.right_operand == 7.0

    def test_parse_expression_decimals(self) -> None:
        """Test parsing expression with decimal numbers."""
        result = parse_expression("3.14 * 2")
        assert result.left_operand == 3.14
        assert result.operator == "*"
        assert result.right_operand == 2.0

    def test_parse_expression_negative_numbers(self) -> None:
        """Test parsing expression with negative number."""
        result = parse_expression("-5 + 10")
        assert result.left_operand == -5.0
        assert result.operator == "+"
        assert result.right_operand == 10.0

    def test_parse_invalid_expression_no_operator(self) -> None:
        """Test that expression without operator raises error."""
        with pytest.raises(ValidationError) as exc_info:
            parse_expression("5 3")
        assert "invalid expression" in str(exc_info.value).lower()

    def test_parse_invalid_expression_invalid_number(self) -> None:
        """Test that expression with invalid number raises error."""
        with pytest.raises(ValidationError) as exc_info:
            parse_expression("abc + 5")
        assert "invalid" in str(exc_info.value).lower()

    def test_parse_empty_expression(self) -> None:
        """Test that empty expression raises error."""
        with pytest.raises(ValidationError) as exc_info:
            parse_expression("")
        assert "empty" in str(exc_info.value).lower() or "enter" in str(exc_info.value).lower()

    def test_parse_expression_stores_raw_input(self) -> None:
        """Test that raw input is stored in Expression."""
        result = parse_expression("5 + 3")
        assert result.raw_input == "5 + 3"

    def test_parse_whitespace_only(self) -> None:
        """Test that whitespace-only input raises error."""
        with pytest.raises(ValidationError):
            parse_expression("   ")

    def test_parse_negative_first_with_subtraction(self) -> None:
        """Test parsing negative number followed by subtraction (fallback path)."""
        # This tests the fallback parsing for -5-3 format
        result = parse_expression("-5-3")
        assert result.left_operand == -5.0
        assert result.operator == "-"
        assert result.right_operand == 3.0

    def test_parse_negative_first_with_multiplication(self) -> None:
        """Test parsing negative number with multiplication (fallback path)."""
        result = parse_expression("-10*2")
        assert result.left_operand == -10.0
        assert result.operator == "*"
        assert result.right_operand == 2.0

    def test_parse_negative_first_with_division(self) -> None:
        """Test parsing negative number with division (fallback path)."""
        result = parse_expression("-20/4")
        assert result.left_operand == -20.0
        assert result.operator == "/"
        assert result.right_operand == 4.0

    def test_parse_negative_minus_negative_fallback(self) -> None:
        """Test parsing negative minus negative (triggers fallback path lines 50-66)."""
        # This format bypasses regex and uses fallback parsing
        result = parse_expression("-5--3")
        assert result.left_operand == -5.0
        assert result.operator == "-"
        assert result.right_operand == -3.0

    def test_parse_positive_plus_negative_fallback(self) -> None:
        """Test parsing positive plus negative (triggers fallback path lines 67-81)."""
        # 5+-3 bypasses regex since "+-3" isn't valid operator+number pattern
        result = parse_expression("5+-3")
        assert result.left_operand == 5.0
        assert result.operator == "+"
        assert result.right_operand == -3.0

    def test_parse_negative_plus_negative_fallback(self) -> None:
        """Test parsing negative plus negative (fallback path)."""
        result = parse_expression("-5+-3")
        assert result.left_operand == -5.0
        assert result.operator == "+"
        assert result.right_operand == -3.0

    def test_parse_positive_multiply_negative_fallback(self) -> None:
        """Test parsing positive multiply negative (fallback path)."""
        result = parse_expression("5*-3")
        assert result.left_operand == 5.0
        assert result.operator == "*"
        assert result.right_operand == -3.0

    def test_parse_decimal_without_leading_digit(self) -> None:
        """Test parsing .5 + 3 (triggers fallback lines 67-81 - no leading digit)."""
        # .5 doesn't match regex \\d+ pattern, so fallback is used
        result = parse_expression(".5 + 3")
        assert result.left_operand == 0.5
        assert result.operator == "+"
        assert result.right_operand == 3.0

    def test_parse_negative_decimal_without_leading_digit(self) -> None:
        """Test parsing -.5 + 3 (triggers fallback lines 50-66)."""
        # -.5 doesn't match regex pattern, uses negative fallback
        result = parse_expression("-.5 + 3")
        assert result.left_operand == -0.5
        assert result.operator == "+"
        assert result.right_operand == 3.0

    def test_parse_decimal_multiply(self) -> None:
        """Test parsing .25 * 4 (triggers fallback)."""
        result = parse_expression(".25 * 4")
        assert result.left_operand == 0.25
        assert result.operator == "*"
        assert result.right_operand == 4.0
