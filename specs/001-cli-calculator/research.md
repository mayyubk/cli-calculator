# Research: CLI Calculator

**Feature**: 001-cli-calculator
**Date**: 2026-01-15
**Status**: Complete

## Research Summary

No NEEDS CLARIFICATION items were identified in the Technical Context. This document captures best practices research for the implementation decisions.

## Decision 1: Expression Parsing Approach

**Decision**: Use simple string splitting and regex for expression parsing

**Rationale**:
- The calculator only supports single operations (no operator precedence needed)
- Format is simple: `operand operator operand`
- No need for complex parsing libraries (AST, tokenizers)
- Regex provides robust whitespace handling

**Alternatives Considered**:
| Alternative | Why Rejected |
|-------------|--------------|
| `eval()` | Security risk - allows arbitrary code execution |
| AST parsing | Over-engineered for simple expressions |
| Third-party parser (pyparsing) | Adds dependency, violates simplicity principle |

## Decision 2: Type Hint Strategy

**Decision**: Use Python 3.12+ native type hints with Union types

**Rationale**:
- Constitution mandates type hints throughout
- Python 3.12+ has improved type hint syntax
- Use `int | float` union for numeric types
- Use `Literal['+', '-', '*', '/']` for operators

**Alternatives Considered**:
| Alternative | Why Rejected |
|-------------|--------------|
| typing module only | Python 3.12 native syntax is cleaner |
| No generics | Would miss opportunities for type safety |
| Runtime type checking (pydantic) | Adds dependency, over-engineered |

## Decision 3: Testing Strategy

**Decision**: pytest with pytest-cov, parametrized tests for operations

**Rationale**:
- Constitution mandates TDD with 90% coverage
- pytest is industry standard for Python
- Parametrized tests reduce boilerplate for arithmetic operations
- pytest-cov provides coverage reporting

**Alternatives Considered**:
| Alternative | Why Rejected |
|-------------|--------------|
| unittest | More verbose, fewer features |
| hypothesis | Property-based testing is overkill for basic calc |
| doctest | Not suitable for comprehensive test coverage |

## Decision 4: Error Handling Pattern

**Decision**: Custom exception classes with clear error messages

**Rationale**:
- Spec requires clear error messages to stderr
- Custom exceptions allow specific handling (ValidationError, DivisionByZeroError)
- Enables consistent error message formatting

**Alternatives Considered**:
| Alternative | Why Rejected |
|-------------|--------------|
| Return error codes | Not Pythonic, harder to handle |
| Generic ValueError | Less specific, harder to provide good messages |
| Result type (Ok/Err) | Adds complexity, not idiomatic Python |

## Decision 5: Package Structure

**Decision**: Single package with submodules (calculator, parser, validators, main)

**Rationale**:
- Follows separation of concerns
- Each module is independently testable
- Clear entry point in main.py
- Aligns with constitution's CLI-First Design principle

**Alternatives Considered**:
| Alternative | Why Rejected |
|-------------|--------------|
| Single file | Harder to test, maintain, and extend |
| Multiple packages | Over-engineered for simple CLI tool |

## Decision 6: REPL Implementation

**Decision**: Simple while loop with input() and try/except

**Rationale**:
- No external dependencies needed
- Standard input() handles stdin naturally
- try/except provides clean error recovery
- KeyboardInterrupt catches Ctrl+C gracefully

**Alternatives Considered**:
| Alternative | Why Rejected |
|-------------|--------------|
| cmd module | Over-engineered for simple REPL |
| prompt_toolkit | Adds heavy dependency |
| asyncio | Unnecessary complexity for sync CLI |

## Open Questions

None - all technical decisions resolved.

## Next Steps

Proceed to Phase 1: Design & Contracts
