"""Integration tests for CLI Calculator."""

import pytest
from io import StringIO
from unittest.mock import patch

from cli_calculator.main import process_input, run_repl


class TestProcessInput:
    """Tests for single expression processing."""

    def test_single_calculation_output(self) -> None:
        """Test that a valid expression produces correct output."""
        result = process_input("5 + 3")
        assert result == "8"

    def test_calculation_with_decimals(self) -> None:
        """Test calculation with decimal result."""
        result = process_input("10 / 4")
        assert result == "2.5"

    def test_invalid_input_returns_error(self) -> None:
        """Test that invalid input returns error message."""
        result = process_input("abc + 5")
        assert "error" in result.lower()

    def test_division_by_zero_returns_error(self) -> None:
        """Test that division by zero returns error message."""
        result = process_input("10 / 0")
        assert "division by zero" in result.lower()


class TestExitCommands:
    """Tests for exit commands."""

    def test_exit_command_quit(self) -> None:
        """Test that 'quit' is recognized as exit command."""
        from cli_calculator.main import is_exit_command
        assert is_exit_command("quit") is True

    def test_exit_command_exit(self) -> None:
        """Test that 'exit' is recognized as exit command."""
        from cli_calculator.main import is_exit_command
        assert is_exit_command("exit") is True

    def test_exit_command_q(self) -> None:
        """Test that 'q' is recognized as exit command."""
        from cli_calculator.main import is_exit_command
        assert is_exit_command("q") is True

    def test_exit_command_case_insensitive(self) -> None:
        """Test that exit commands are case insensitive."""
        from cli_calculator.main import is_exit_command
        assert is_exit_command("QUIT") is True
        assert is_exit_command("Exit") is True
        assert is_exit_command("Q") is True

    def test_non_exit_command(self) -> None:
        """Test that regular input is not exit command."""
        from cli_calculator.main import is_exit_command
        assert is_exit_command("5 + 3") is False


class TestREPL:
    """Tests for REPL functionality."""

    def test_repl_with_quit(self) -> None:
        """Test REPL exits on quit command."""
        inputs = ["5 + 3", "quit"]
        with patch("builtins.input", side_effect=inputs):
            with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
                run_repl()
                output = mock_stdout.getvalue()
                assert "8" in output
                assert "goodbye" in output.lower()

    def test_repl_error_recovery(self) -> None:
        """Test REPL continues after error."""
        inputs = ["abc + 5", "5 + 3", "quit"]
        with patch("builtins.input", side_effect=inputs):
            with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
                run_repl()
                output = mock_stdout.getvalue()
                assert "error" in output.lower()
                assert "8" in output

    def test_repl_empty_input_continues(self) -> None:
        """Test REPL continues on empty input."""
        inputs = ["", "  ", "5 + 3", "quit"]
        with patch("builtins.input", side_effect=inputs):
            with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
                run_repl()
                output = mock_stdout.getvalue()
                assert "8" in output

    def test_repl_keyboard_interrupt(self) -> None:
        """Test REPL handles KeyboardInterrupt gracefully."""
        with patch("builtins.input", side_effect=KeyboardInterrupt):
            with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
                run_repl()
                output = mock_stdout.getvalue()
                assert "goodbye" in output.lower()

    def test_repl_eof_error(self) -> None:
        """Test REPL handles EOFError gracefully."""
        with patch("builtins.input", side_effect=EOFError):
            with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
                run_repl()
                output = mock_stdout.getvalue()
                assert "goodbye" in output.lower()


class TestMain:
    """Tests for main entry point."""

    def test_main_runs_repl(self) -> None:
        """Test that main() calls run_repl()."""
        from cli_calculator.main import main
        with patch("cli_calculator.main.run_repl") as mock_repl:
            main()
            mock_repl.assert_called_once()
