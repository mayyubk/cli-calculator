<!--
Sync Impact Report
===================
Version change: 0.0.0 → 1.0.0
Added sections:
  - Principle I: Type Safety
  - Principle II: CLI-First Design
  - Principle III: Test-Driven Development
  - Principle IV: Package Distribution
  - Section: Technical Stack
  - Section: Development Workflow
  - Governance rules
Removed sections: None (initial version)
Templates requiring updates: ✅ None (initial setup)
Follow-up TODOs: None
-->

# CLI Calculator Constitution

## Core Principles

### I. Type Safety

All Python code MUST use type hints throughout the codebase. This includes:
- Function parameters and return types
- Class attributes and methods
- Variables where type inference is ambiguous

**Rationale**: Type hints improve code readability, enable static analysis with tools like mypy, and catch bugs before runtime.

### II. CLI-First Design

The calculator MUST operate as a command-line interface application:
- Accept input via stdin or command-line arguments
- Output results to stdout
- Report errors to stderr with meaningful messages
- Support both interactive (REPL) and single-expression modes

**Rationale**: CLI design ensures the tool is scriptable, testable, and integrates well with Unix pipelines.

### III. Test-Driven Development

All arithmetic operations MUST have corresponding unit tests:
- Tests written before implementation (Red-Green-Refactor)
- Edge cases covered (division by zero, invalid input, overflow)
- Minimum 90% code coverage target

**Rationale**: TDD ensures reliability of mathematical operations and prevents regressions.

### IV. Package Distribution

The project MUST be installable via pip:
- Proper `pyproject.toml` or `setup.py` configuration
- Entry point defined for CLI access
- Dependencies explicitly declared
- Version following semantic versioning (MAJOR.MINOR.PATCH)

**Rationale**: pip packaging enables easy installation, distribution, and dependency management.

### V. Input Validation

All user input MUST be validated before processing:
- Numeric inputs only for operands
- Supported operators: +, -, *, /
- Graceful handling of malformed expressions
- Clear error messages for invalid input

**Rationale**: Robust input validation prevents crashes and provides good user experience.

### VI. Simplicity

Follow YAGNI (You Aren't Gonna Need It) principles:
- Implement only required features (basic arithmetic)
- Avoid premature optimization
- Keep codebase minimal and focused

**Rationale**: Simplicity reduces bugs, improves maintainability, and speeds development.

## Technical Stack

- **Language**: Python 3.12+
- **Type Checking**: Type hints with mypy validation
- **Testing**: pytest for unit tests
- **Packaging**: pip with pyproject.toml
- **Code Style**: PEP 8 compliant

## Development Workflow

1. Write failing test for new functionality
2. Implement minimal code to pass test
3. Refactor while keeping tests green
4. Ensure type hints are complete
5. Run mypy for static type checking
6. Submit for review

## Governance

- This constitution supersedes all other development practices
- Amendments require documentation and version increment
- All code changes MUST comply with stated principles
- Use CLAUDE.md for runtime development guidance

**Version**: 1.0.0 | **Ratified**: 2026-01-15 | **Last Amended**: 2026-01-15
