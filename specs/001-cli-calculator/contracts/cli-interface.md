# CLI Interface Contract: CLI Calculator

**Version**: 1.0.0
**Date**: 2026-01-15

## Overview

This document defines the command-line interface contract for the CLI Calculator application.

## Installation

```bash
pip install cli-calculator
```

## Command Entry Point

```bash
calc
# or
python -m cli_calculator
```

## Input Format

### Expression Syntax

```
<operand> <operator> <operand>
```

| Component | Type | Valid Values | Examples |
|-----------|------|--------------|----------|
| operand | number | Integer or float | `5`, `-10`, `3.14`, `0.001` |
| operator | symbol | `+`, `-`, `*`, `/` | `+` |

### Valid Input Examples

```
5 + 3
10 - 4
3.14 * 2
100 / 4
-5 + 10
0.1 + 0.2
```

### Whitespace Handling

- Leading/trailing whitespace: **Trimmed**
- Whitespace around operator: **Optional**
- Multiple spaces: **Collapsed**

```
# All equivalent:
5 + 3
5+3
  5  +  3
```

## Output Format

### Success Response

**Stream**: stdout
**Format**: Result value on single line

```
> 5 + 3
8

> 10 / 4
2.5

> 6 * 7
42
```

**Display Rules**:
- Whole numbers display without decimal (e.g., `8` not `8.0`)
- Decimals display with significant digits

### Error Response

**Stream**: stderr
**Format**: `Error: <message>`

| Error Type | Message |
|------------|---------|
| Invalid number | `Error: Invalid input - 'abc' is not a number` |
| Invalid operator | `Error: Invalid operator '@'. Use +, -, *, or /` |
| Division by zero | `Error: Division by zero is not allowed` |
| Empty input | `Error: Please enter an expression` |
| Malformed | `Error: Invalid expression format. Use: number operator number` |

## Interactive Mode (REPL)

### Startup

```
CLI Calculator
Enter expressions (e.g., 5 + 3) or 'quit' to exit
----------------------------------------
>
```

### Exit Commands

| Command | Action |
|---------|--------|
| `quit` | Exit with message "Goodbye!" |
| `exit` | Exit with message "Goodbye!" |
| `q` | Exit with message "Goodbye!" |
| Ctrl+C | Exit with message "Goodbye!" |

### Exit Codes

| Code | Meaning |
|------|---------|
| 0 | Normal exit (user quit) |
| 1 | Error exit (unhandled exception) |

## Single Expression Mode

For scripting, pass expression via stdin:

```bash
echo "5 + 3" | calc
# Output: 8

echo "10 / 0" | calc
# Output (stderr): Error: Division by zero is not allowed
```

## Examples

### Interactive Session

```
$ calc
CLI Calculator
Enter expressions (e.g., 5 + 3) or 'quit' to exit
----------------------------------------
> 10 + 5
15
> 20 - 8
12
> 6 * 7
42
> 15 / 3
5
> 10 / 0
Error: Division by zero is not allowed
> abc + 5
Error: Invalid input - 'abc' is not a number
> quit
Goodbye!
```

### Piped Input

```bash
$ echo "100 / 4" | calc
25

$ printf "5 + 3\n10 * 2" | calc
8
20
```
