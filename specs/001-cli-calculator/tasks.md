# Tasks: CLI Calculator

**Input**: Design documents from `/specs/001-cli-calculator/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/

**Tests**: Included per constitution (TDD mandated with 90% coverage target)

**Organization**: Tasks grouped by user story for independent implementation and testing.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `cli_calculator/`, `tests/` at repository root

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project directory structure: `cli_calculator/`, `tests/`
- [x] T002 Create `pyproject.toml` with project metadata and entry point `calc`
- [x] T003 [P] Create `cli_calculator/__init__.py` with version `__version__ = "0.1.0"`
- [x] T004 [P] Create `tests/__init__.py`
- [x] T005 [P] Install dev dependencies: `pip install pytest pytest-cov`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T006 Create custom exception classes in `cli_calculator/exceptions.py`:
  - `CalculatorError(Exception)` base class
  - `ValidationError(CalculatorError)` for invalid input
  - `DivisionByZeroError(CalculatorError)` for division by zero
- [x] T007 [P] Create type definitions in `cli_calculator/types.py`:
  - `Operator = Literal['+', '-', '*', '/']`
  - `Expression` NamedTuple
  - `Result` NamedTuple

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - Basic Calculation (Priority: P1) 🎯 MVP

**Goal**: Perform single arithmetic calculation with two numbers and an operator

**Independent Test**: Enter "5 + 3" and verify output is "8"

### Tests for User Story 1

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T008 [P] [US1] Create test file `tests/test_calculator.py` with test cases:
  - `test_add_two_integers()`
  - `test_subtract_two_integers()`
  - `test_multiply_two_integers()`
  - `test_divide_two_integers()`

### Implementation for User Story 1

- [x] T009 [US1] Implement `add(a: float, b: float) -> float` in `cli_calculator/calculator.py`
- [x] T010 [US1] Implement `subtract(a: float, b: float) -> float` in `cli_calculator/calculator.py`
- [x] T011 [US1] Implement `multiply(a: float, b: float) -> float` in `cli_calculator/calculator.py`
- [x] T012 [US1] Implement `divide(a: float, b: float) -> float` in `cli_calculator/calculator.py`
- [x] T013 [US1] Implement `calculate(left: float, op: Operator, right: float) -> float` dispatcher in `cli_calculator/calculator.py`
- [x] T014 [US1] Run tests and verify all pass: `pytest tests/test_calculator.py -v`

**Checkpoint**: Basic arithmetic operations work correctly

---

## Phase 4: User Story 2 - Decimal Numbers (Priority: P1)

**Goal**: Support floating-point numbers in calculations

**Independent Test**: Enter "3.14 * 2" and verify output is "6.28"

### Tests for User Story 2

- [x] T015 [P] [US2] Add decimal test cases to `tests/test_calculator.py`:
  - `test_add_decimals()`
  - `test_multiply_decimal_and_integer()`
  - `test_divide_with_decimal_result()`

### Implementation for User Story 2

- [x] T016 [US2] Verify existing calculator functions handle float inputs (should already work)
- [x] T017 [US2] Run tests: `pytest tests/test_calculator.py -v`

**Checkpoint**: Decimal numbers work in all operations

---

## Phase 5: User Story 3 - Input Validation (Priority: P1)

**Goal**: Validate user input and show clear error messages for invalid entries

**Independent Test**: Enter "abc + 5" and verify error message is displayed

### Tests for User Story 3

- [x] T018 [P] [US3] Create test file `tests/test_validators.py` with test cases:
  - `test_validate_number_valid_integer()`
  - `test_validate_number_valid_float()`
  - `test_validate_number_invalid_string()`
  - `test_validate_operator_valid()`
  - `test_validate_operator_invalid()`

- [x] T019 [P] [US3] Create test file `tests/test_parser.py` with test cases:
  - `test_parse_valid_expression()`
  - `test_parse_expression_with_spaces()`
  - `test_parse_expression_no_spaces()`
  - `test_parse_invalid_expression()`

### Implementation for User Story 3

- [x] T020 [US3] Implement `validate_number(value: str) -> float` in `cli_calculator/validators.py`
- [x] T021 [US3] Implement `validate_operator(op: str) -> Operator` in `cli_calculator/validators.py`
- [x] T022 [US3] Implement `parse_expression(input_str: str) -> Expression` in `cli_calculator/parser.py`
- [x] T023 [US3] Run tests: `pytest tests/test_validators.py tests/test_parser.py -v`

**Checkpoint**: Invalid input is rejected with clear error messages

---

## Phase 6: User Story 4 - Division by Zero Protection (Priority: P1)

**Goal**: Prevent division by zero and show clear error message

**Independent Test**: Enter "10 / 0" and verify error message is displayed

### Tests for User Story 4

- [x] T024 [P] [US4] Add division by zero test to `tests/test_calculator.py`:
  - `test_divide_by_zero_raises_error()`
  - `test_divide_by_zero_float()`

### Implementation for User Story 4

- [x] T025 [US4] Update `divide()` in `cli_calculator/calculator.py` to check for zero divisor
- [x] T026 [US4] Raise `DivisionByZeroError` with message "Division by zero is not allowed"
- [x] T027 [US4] Run tests: `pytest tests/test_calculator.py::test_divide_by_zero -v`

**Checkpoint**: Division by zero is safely handled

---

## Phase 7: User Story 5 - Continuous Calculation Mode (Priority: P2)

**Goal**: REPL loop for multiple calculations without restarting

**Independent Test**: Perform multiple calculations, then type "quit" to exit

### Tests for User Story 5

- [x] T028 [P] [US5] Create test file `tests/test_integration.py` with test cases:
  - `test_single_calculation_output()`
  - `test_exit_commands()` (quit, exit, q)
  - `test_error_recovery_continues_loop()`

### Implementation for User Story 5

- [x] T029 [US5] Implement `run_repl()` function in `cli_calculator/main.py`:
  - Print welcome message
  - Loop: prompt ">" , read input, process, print result
  - Handle quit/exit/q commands
  - Handle KeyboardInterrupt (Ctrl+C)
- [x] T030 [US5] Implement `main()` entry point in `cli_calculator/main.py`
- [x] T031 [US5] Add `[project.scripts]` entry point `calc = "cli_calculator.main:main"` to `pyproject.toml`
- [x] T032 [US5] Run integration tests: `pytest tests/test_integration.py -v`

**Checkpoint**: REPL mode works with graceful exit

---

## Phase 8: User Story 6 - Clear Result Display (Priority: P2)

**Goal**: Format results appropriately (integers as integers, decimals as decimals)

**Independent Test**: Enter "8 / 2" and verify output is "4" (not "4.0")

### Tests for User Story 6

- [x] T033 [P] [US6] Add formatting tests to `tests/test_calculator.py`:
  - `test_format_result_integer()`
  - `test_format_result_decimal()`

### Implementation for User Story 6

- [x] T034 [US6] Implement `format_result(value: float) -> str` in `cli_calculator/main.py`:
  - Return integer string if value is whole number
  - Return decimal string otherwise
- [x] T035 [US6] Update REPL to use `format_result()` for output
- [x] T036 [US6] Run tests: `pytest tests/test_calculator.py::test_format_result -v`

**Checkpoint**: Results display in user-friendly format

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: Final cleanup and validation

- [x] T037 [P] Run full test suite with coverage: `pytest --cov=cli_calculator --cov-report=term-missing`
- [x] T038 [P] Verify coverage meets 90% target (constitution requirement) - **Achieved: 96.32%**
- [x] T039 [P] Run type checker: `pip install mypy && mypy cli_calculator/` - **No issues found**
- [x] T040 Install package in dev mode: `pip install -e .`
- [x] T041 Validate quickstart.md scenarios manually
- [x] T042 Final code review for PEP 8 compliance

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-8)**: All depend on Foundational phase completion
  - US1 (Basic Calc) → US2 (Decimals) → US3 (Validation) → US4 (Div Zero) build on each other
  - US5 (REPL) and US6 (Display) depend on US1-US4
- **Polish (Phase 9)**: Depends on all user stories being complete

### User Story Dependencies

| Story | Depends On | Can Parallelize With |
|-------|------------|---------------------|
| US1 (Basic Calc) | Foundational | - |
| US2 (Decimals) | US1 | - |
| US3 (Validation) | US1 | - |
| US4 (Div Zero) | US1 | US2, US3 |
| US5 (REPL) | US1-US4 | US6 |
| US6 (Display) | US1 | US5 |

### Within Each User Story

1. Tests written FIRST and must FAIL
2. Implementation to make tests pass
3. Verify all tests pass before moving on

### Parallel Opportunities

- T003, T004, T005 can run in parallel (Setup)
- T006, T007 can run in parallel (Foundational)
- All test tasks marked [P] can run in parallel within their phase
- US5 and US6 can run in parallel after US1-US4 complete

---

## Implementation Strategy

### MVP First (User Stories 1-4)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational
3. Complete Phase 3-6: User Stories 1-4 (P1 priority)
4. **STOP and VALIDATE**: Calculator performs all basic operations correctly
5. Deploy MVP

### Incremental Delivery

1. Setup + Foundational → Foundation ready
2. US1 (Basic Calc) → Core calculator works
3. US2 (Decimals) → Float support added
4. US3 (Validation) → Input errors handled
5. US4 (Div Zero) → Safe division
6. US5 (REPL) → Interactive mode
7. US6 (Display) → Polished output

---

## Summary

| Phase | Tasks | Purpose |
|-------|-------|---------|
| 1. Setup | T001-T005 (5) | Project structure |
| 2. Foundational | T006-T007 (2) | Exceptions, types |
| 3. US1 Basic Calc | T008-T014 (7) | Core arithmetic |
| 4. US2 Decimals | T015-T017 (3) | Float support |
| 5. US3 Validation | T018-T023 (6) | Input validation |
| 6. US4 Div Zero | T024-T027 (4) | Division safety |
| 7. US5 REPL | T028-T032 (5) | Interactive mode |
| 8. US6 Display | T033-T036 (4) | Output formatting |
| 9. Polish | T037-T042 (6) | Final validation |

**Total Tasks**: 42
**MVP Tasks (P1)**: 24 (through US4)
**Enhancement Tasks (P2)**: 12 (US5 + US6)
**Polish Tasks**: 6
