# Sloperator

A tree-walking interpreter for SlopLang, written in Python.

## Run

```bash
uv run sloperator.py path/to/program.slop
uv run sloperator.py --check path/to/program.slop  # syntax check only
```

`--check` exits `0` for lexically and syntactically valid files; otherwise it prints the first error.

## Validation

```bash
uv run pytest              # tests
uv run ruff format --check # formatting
uv run ruff check          # linting
uv run ty check            # type checking
```

## Language

Programs use the `.slop` extension. See [docs/spec.md](docs/spec.md) for the complete language specification, including syntax, values, variables, and control flow.

```slop
slop count = 0✨
ralph count < 3 {
    hallucinate(count)✨
    count = count + 1✨
}
```

## Layout

- `sloperator.py`: command-line entrypoint
- `sloperator/{lexer,parser,evaluator}/`: source to tokens to AST to values
- `sloperator/runner.py`: runs source through all three stages
- `docs/spec.md`: the language specification
- `examples/`: example programs; `tests/`: pytest suite
- `playground/`: web server and editor page for running programs

## Playground

Run `uv run playground/server.py`, then open <http://localhost:8080>.
