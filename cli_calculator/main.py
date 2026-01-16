"""CLI entry point for calculator."""

import sys

from cli_calculator.parser import parse_expression
from cli_calculator.calculator import calculate
from cli_calculator.exceptions import CalculatorError

EXIT_COMMANDS = {"quit", "exit", "q"}


def format_result(value: float) -> str:
    """Format a calculation result for display.

    Args:
        value: The numeric result

    Returns:
        Formatted string (integer if whole number, decimal otherwise)
    """
    if value == int(value):
        return str(int(value))
    return str(value)


def is_exit_command(input_str: str) -> bool:
    """Check if input is an exit command.

    Args:
        input_str: User input string

    Returns:
        True if input is an exit command
    """
    return input_str.strip().lower() in EXIT_COMMANDS


def process_input(input_str: str) -> str:
    """Process a single calculation input.

    Args:
        input_str: Expression string (e.g., "5 + 3")

    Returns:
        Result string or error message
    """
    try:
        expression = parse_expression(input_str)
        result = calculate(
            expression.left_operand,
            expression.operator,
            expression.right_operand,
        )
        return format_result(result)
    except CalculatorError as e:
        return str(e)


def run_repl() -> None:
    """Run the calculator REPL (Read-Eval-Print Loop)."""
    print("CLI Calculator")
    print('Enter expressions (e.g., 5 + 3) or "quit" to exit')
    print("-" * 40)

    while True:
        try:
            user_input = input("> ").strip()

            if not user_input:
                continue

            if is_exit_command(user_input):
                print("Goodbye!")
                break

            result = process_input(user_input)
            print(result)

        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except EOFError:
            print("\nGoodbye!")
            break


def main() -> None:
    """Main entry point for the calculator."""
    run_repl()


if __name__ == "__main__":
    main()
