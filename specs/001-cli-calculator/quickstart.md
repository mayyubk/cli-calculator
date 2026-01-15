# Quickstart: CLI Calculator

## Prerequisites

- Python 3.12+
- pip

## Installation

### From Source (Development)

```bash
# Clone and enter directory
cd cilCaculator

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # Linux/macOS
# or: venv\Scripts\activate  # Windows

# Install in development mode
pip install -e .

# Install dev dependencies
pip install pytest pytest-cov
```

### From pip (After Publishing)

```bash
pip install cli-calculator
```

## Usage

### Start Calculator

```bash
calc
```

### Perform Calculations

```
CLI Calculator
Enter expressions (e.g., 5 + 3) or 'quit' to exit
----------------------------------------
> 10 + 5
15
> 3.14 * 2
6.28
> 100 / 4
25
> quit
Goodbye!
```

### Supported Operations

| Operation | Symbol | Example |
|-----------|--------|---------|
| Addition | `+` | `5 + 3` → `8` |
| Subtraction | `-` | `10 - 4` → `6` |
| Multiplication | `*` | `6 * 7` → `42` |
| Division | `/` | `15 / 3` → `5` |

### Input Types

- Integers: `5`, `-10`, `0`
- Decimals: `3.14`, `-2.5`, `0.001`

### Exit Commands

- `quit`
- `exit`
- `q`
- `Ctrl+C`

## Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=cli_calculator --cov-report=term-missing

# Run specific test file
pytest tests/test_calculator.py
```

## Project Structure

```
cli_calculator/
├── __init__.py       # Package version
├── calculator.py     # Arithmetic operations
├── parser.py         # Expression parsing
├── validators.py     # Input validation
└── main.py           # CLI entry point

tests/
├── test_calculator.py
├── test_parser.py
├── test_validators.py
└── test_integration.py
```

## Error Handling

The calculator provides clear error messages:

```
> abc + 5
Error: Invalid input - 'abc' is not a number

> 5 @ 3
Error: Invalid operator '@'. Use +, -, *, or /

> 10 / 0
Error: Division by zero is not allowed
```

## Next Steps

1. Run `/sp.tasks` to generate implementation tasks
2. Follow TDD: Write tests first, then implement
3. Ensure 90% code coverage
4. Run `mypy` for type checking
