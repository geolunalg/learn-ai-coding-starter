# AGENTS.md

Sloperator is a tree-walking interpreter for SlopLang (`.slop`), written in Python 3.13 and managed with `uv`. There are no runtime dependencies; pytest, ruff, and ty are dev dependencies.

## Layout

- `sloperator.py`: thin command-line entrypoint.
- `sloperator/runner.py`: wires the pipeline together (`lexer` -> `parser` -> `evaluator`) and exposes `run_source`, the usual helper in tests.
- `sloperator/lexer/scanner.py`: produces tokens. `sloperator/parser/parser.py`: builds the AST. `sloperator/evaluator/interpreter.py`: executes it.
- `examples/`: sample programs. `tests/`: pytest suite.
- `playground/`: web server and editor page (`uv run playground/server.py [port]`, default 8080).
- `docs/spec.md`: the language reference.

## Validation

Run from the repo root so `uv run` uses the pinned Python 3.13 environment. Run all four, in this order:

```bash
uv run pytest
uv run ruff format --check
uv run ruff check
uv run ty check
```

The `validate` skill runs the first three checks only, so run `uv run ty check` yourself.

After any code changes, run the `ruff` formatter:

```bash
uv run ruff format
```

Comparison tests live in `tests/test_comparisons.py`; run them with:

```bash
uv run pytest tests/test_comparisons.py
```

## Regression tests

Add a regression test whenever you fix a bug that the existing suite did not catch. The test should fail on the old behavior and pin the specific outcome, including exact error text and line numbers when the bug was in diagnostics.

- Put parser/lexer regressions in `tests/test_lexer_regression.py` or alongside the relevant `test_*.py`; keep the bug's context in a short docstring.
- Evaluator regressions usually call `run_source(...)` and assert on `stdout`/`stderr`; CLI regressions use `subprocess` with `sys.executable`.
- Do not add deliberately broken programs to `examples/`: `tests/test_examples.py` runs every example and requires exit `0`, non-empty stdout, and empty stderr.

## Language behavior

See [`docs/spec.md`](docs/spec.md) for syntax, values, variables, control flow, and error behavior. Keep it in sync when behavior changes. Preserve emoji and curly quotes in `.slop` files and error-message assertions; the language is UTF-8 only.
