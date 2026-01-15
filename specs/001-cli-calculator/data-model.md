# Data Model: CLI Calculator

**Feature**: 001-cli-calculator
**Date**: 2026-01-15

## Overview

The CLI Calculator is a stateless application. Data flows through the system without persistence. This document defines the internal data structures used during calculation.

## Entities

### Expression

Represents a user-entered calculation expression.

| Field | Type | Description | Validation |
|-------|------|-------------|------------|
| raw_input | str | Original user input | Non-empty string |
| left_operand | float | First number | Valid numeric value |
| operator | Literal['+', '-', '*', '/'] | Mathematical operator | One of: +, -, *, / |
| right_operand | float | Second number | Valid numeric value |

**Example**:
```python
Expression(
    raw_input="10 + 5",
    left_operand=10.0,
    operator="+",
    right_operand=5.0
)
```

### Result

Represents the output of a calculation.

| Field | Type | Description |
|-------|------|-------------|
| value | float | Calculated result |
| display | str | Formatted string for output |

**Display Rules**:
- If value is a whole number, display as integer (e.g., `8` not `8.0`)
- If value has decimals, display with appropriate precision

**Example**:
```python
Result(value=15.0, display="15")
Result(value=2.5, display="2.5")
```

### CalculatorError

Represents an error condition.

| Field | Type | Description |
|-------|------|-------------|
| error_type | str | Category of error |
| message | str | User-friendly error message |

**Error Types**:
| Type | Trigger | Message Format |
|------|---------|----------------|
| INVALID_INPUT | Non-numeric operand | "Error: Invalid input - '{value}' is not a number" |
| INVALID_OPERATOR | Unknown operator | "Error: Invalid operator '{op}'. Use +, -, *, or /" |
| DIVISION_BY_ZERO | Divide by 0 | "Error: Division by zero is not allowed" |
| EMPTY_INPUT | Blank input | "Error: Please enter an expression" |
| PARSE_ERROR | Malformed expression | "Error: Invalid expression format. Use: number operator number" |

## Data Flow

```
┌─────────────┐     ┌──────────────┐     ┌────────────┐     ┌────────────┐
│  User Input │────>│    Parser    │────>│ Calculator │────>│   Result   │
│   (string)  │     │ (Expression) │     │  (compute) │     │  (output)  │
└─────────────┘     └──────────────┘     └────────────┘     └────────────┘
                           │                    │
                           v                    v
                    ┌──────────────┐     ┌──────────────┐
                    │  Validation  │     │ Error Check  │
                    │    Error     │     │ (div by 0)   │
                    └──────────────┘     └──────────────┘
```

## State Transitions

The calculator is stateless - each expression is independent. However, the REPL has states:

```
┌─────────┐     input      ┌────────────┐
│ WAITING │ ─────────────> │ PROCESSING │
└─────────┘                └────────────┘
     ^                           │
     │     result/error          │
     └───────────────────────────┘

     │     quit/exit/Ctrl+C
     v
┌─────────┐
│  EXIT   │
└─────────┘
```

## Type Definitions (Python)

```python
from typing import Literal, NamedTuple

Operator = Literal['+', '-', '*', '/']

class Expression(NamedTuple):
    raw_input: str
    left_operand: float
    operator: Operator
    right_operand: float

class Result(NamedTuple):
    value: float
    display: str

class CalculatorError(Exception):
    def __init__(self, error_type: str, message: str):
        self.error_type = error_type
        self.message = message
        super().__init__(message)
```
