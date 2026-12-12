# AGENTS.md

Sloperator is a tree-walking interpreter for SlopLang (`.slop`), written in Python 3.13 and managed with `uv`. There are no runtime dependencies; pytest, ruff, and ty are dev dependencies.

## Commands

Run from the repo root. Use `uv run` so the pinned Python 3.13 environment is used.

- Run a program: `uv run sloperator.py path/to/program.slop`
- Lex/parse only: `uv run sloperator.py --check path/to/program.slop`
  - `--check` ignores runtime errors; exit codes are `0` success, `1` SlopLang error, `2` usage/file error.
- Single test: `uv run pytest tests/test_evaluator.py::test_name -q`
- Full validation, in order:

  ```bash
  uv run pytest
  uv run ruff format --check
  uv run ruff check
  uv run ty check
  ```

  The `validate` skill runs the first three checks only; `README.md` also specifies `uv run ty check`.

## Architecture

- `sloperator.py` is a thin CLI.
- `sloperator/runner.py` wires the pipeline together (`lexer` -> `parser` -> `evaluator`) and exposes `run_source`, the usual helper in tests.
- `sloperator/lexer/scanner.py` produces tokens, `sloperator/parser/parser.py` builds the AST, and `sloperator/evaluator/interpreter.py` executes it.
- `docs/spec.md` is the language reference. Keep it in sync with behavior changes.
- Playground: `uv run playground/server.py [port]` (default 8080). It shells out to `sloperator.py` with a 5-second timeout and appends results to `logs/runs.log`.

## SlopLang gotchas

- Statements end with `✨`; comments start with `—`; strings use `“` and `”`. Straight quotes, `;`, and `//` are lexical errors.
- Conditions must be booleans (`✅`/`❌`); there is no truthiness. `loadbearing` is immutable. There is no `break`, `continue`, or `for`.
- Preserve emoji and curly quotes when editing `.slop` files or error-message assertions. UTF-8 only.
- Current divergence: `ralph` runs its body once before checking the condition, while `docs/spec.md` says it checks first. No test covers a `ralph ❌` first iteration.

## Tests

- `tests/test_examples.py` automatically runs every `examples/*.slop`; each example must exit `0`, print something, and write nothing to stderr. Do not add deliberately broken examples there.
- Evaluator tests typically call `run_source(...)` and assert on `stdout`/`stderr`; CLI tests use `subprocess` with `sys.executable`.
- pytest is configured with `testpaths = ["tests"]` and `pythonpath = ["."]`, so run it from the repo root.
