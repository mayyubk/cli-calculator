---
name: cli-calculator
description: Creates a basic command-line calculator application. Use when the user asks to create a calculator, build a CLI calc, make a math tool, or implement arithmetic operations in a terminal app.
allowed-tools: Read, Write, Edit, Bash
---

# CLI Calculator Skill

This skill helps you create a basic command-line interface (CLI) calculator application.

## Instructions

When asked to create a CLI calculator, follow these steps:

1. **Ask the user for their preferred programming language** if not specified (Python, Node.js, Go, Rust, etc.)

2. **Implement core features:**
   - Basic arithmetic: addition (+), subtraction (-), multiplication (*), division (/)
   - Input validation to handle invalid expressions
   - Error handling for division by zero
   - A REPL (Read-Eval-Print Loop) for continuous calculations
   - Exit command (e.g., `quit`, `exit`, or `q`)

3. **Follow these best practices:**
   - Use clear prompts for user input
   - Display helpful error messages
   - Support decimal numbers
   - Show results with appropriate precision

## Example Implementations

### Python CLI Calculator

```python
#!/usr/bin/env python3
"""Basic CLI Calculator"""

def calculate(expression: str) -> float:
    """Evaluate a mathematical expression."""
    # Only allow safe characters
    allowed = set('0123456789+-*/.(). ')
    if not all(c in allowed for c in expression):
        raise ValueError("Invalid characters in expression")

    try:
        result = eval(expression)
        return result
    except ZeroDivisionError:
        raise ValueError("Division by zero")
    except Exception as e:
        raise ValueError(f"Invalid expression: {e}")

def main():
    print("CLI Calculator")
    print("Enter expressions (e.g., 2 + 2) or 'quit' to exit")
    print("-" * 40)

    while True:
        try:
            expr = input("> ").strip()

            if expr.lower() in ('quit', 'exit', 'q'):
                print("Goodbye!")
                break

            if not expr:
                continue

            result = calculate(expr)
            print(f"= {result}")

        except ValueError as e:
            print(f"Error: {e}")
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break

if __name__ == "__main__":
    main()
```

### Node.js CLI Calculator

```javascript
#!/usr/bin/env node
const readline = require('readline');

const rl = readline.createInterface({
  input: process.stdin,
  output: process.stdout
});

function calculate(expression) {
  // Validate expression contains only safe characters
  if (!/^[\d\s+\-*/().]+$/.test(expression)) {
    throw new Error('Invalid characters in expression');
  }

  try {
    const result = Function(`'use strict'; return (${expression})`)();
    if (!isFinite(result)) {
      throw new Error('Division by zero or invalid result');
    }
    return result;
  } catch (e) {
    throw new Error(`Invalid expression: ${e.message}`);
  }
}

function prompt() {
  rl.question('> ', (input) => {
    const expr = input.trim();

    if (['quit', 'exit', 'q'].includes(expr.toLowerCase())) {
      console.log('Goodbye!');
      rl.close();
      return;
    }

    if (expr) {
      try {
        const result = calculate(expr);
        console.log(`= ${result}`);
      } catch (e) {
        console.log(`Error: ${e.message}`);
      }
    }

    prompt();
  });
}

console.log('CLI Calculator');
console.log('Enter expressions (e.g., 2 + 2) or "quit" to exit');
console.log('-'.repeat(40));
prompt();
```

## Usage

After creating the calculator:

**Python:**
```bash
python calculator.py
```

**Node.js:**
```bash
node calculator.js
```

## Sample Session

```
CLI Calculator
Enter expressions (e.g., 2 + 2) or 'quit' to exit
----------------------------------------
> 2 + 2
= 4
> 10 / 3
= 3.3333333333333335
> (5 + 3) * 2
= 16
> 10 / 0
Error: Division by zero
> quit
Goodbye!
```

## Optional Enhancements

If the user requests advanced features, consider adding:

- **History**: Store previous calculations
- **Variables**: Allow storing values (e.g., `x = 5`)
- **Functions**: Support sqrt, sin, cos, etc.
- **Help command**: Show available operations
- **Configuration file**: Custom settings
