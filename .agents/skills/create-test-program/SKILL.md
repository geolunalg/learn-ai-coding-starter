---
name: create-test-program
description: Use when adding a small example program and an exact-output test for a SlopLang language feature. Reads docs/spec.md, writes the example in examples/, and pins its stdout in tests/test_example_outputs.py.
---

# Create a Test Program

Turn a language feature into a focused example plus a test that pins its exact stdout.

## Workflow

1. **Read the specification.** Read `docs/spec.md` and find the feature. Note its
   syntax, allowed values, output formatting, and any error behavior. The spec is
   authoritative; do not infer behavior from other languages. If the feature is
   not in the spec, stop and report the mismatch instead of guessing.

2. **Choose an example filename.** Use `examples/<feature>.slop` with a short,
   lowercase, descriptive name (for example `examples/countdown.slop`). If that
   name already exists, use `examples/<feature>_<aspect>.slop`. Never overwrite an
   existing example.

3. **Write the example.** Keep it self-contained, deterministic, and short enough
   to read in one screen. It should demonstrate the feature directly, including a
   useful edge case when the spec calls one out. Follow the language rules:
   - UTF-8 only. Use `“` and `”` for strings, `—` for comments, and `✨` after
     declarations, assignments, `ship`, and expression statements.
   - Do not use straight quotes, semicolons, or `//` comments.
   - End with a newline. Make sure it prints something and does not rely on
     unsupported features.
   - Do not add deliberately broken programs to `examples/`:
     `tests/test_examples.py` requires every example to exit `0`, write to stdout,
     and leave stderr empty.

4. **Run it and capture stdout exactly.** Run the example with:

   ```bash
   uv run sloperator.py examples/<feature>.slop
   ```

   Confirm stderr is empty and the exit code is `0`. Copy the stdout verbatim;
   do not reformat it, strip trailing whitespace, or guess at the output.

5. **Add the exact-output test.** Open `tests/test_example_outputs.py` and add one
   entry to `EXPECTED_OUTPUTS`, keyed by the example's filename stem. The expected
   string must include every newline, including the final one, and preserve emoji
   and curly quotes. The test asserts exact `stdout`, empty `stderr`, and exit
   code `0`:

   ```python
   """Exact stdout for example programs that demonstrate specific language features."""

   from pathlib import Path

   import pytest

   from sloperator.runner import run_source

   EXAMPLES = Path(__file__).resolve().parent.parent / "examples"

   EXPECTED_OUTPUTS = {
       "countdown": "3\n2\n1\nliftoff\n",
       # "feature": "exact\noutput\n",
   }


   @pytest.mark.parametrize(("name", "expected"), EXPECTED_OUTPUTS.items())
   def test_example_output(name: str, expected: str):
       source = (EXAMPLES / f"{name}.slop").read_text(encoding="utf-8")
       result = run_source(source)

       assert result.stdout == expected
       assert result.stderr == ""
       assert result.exit_code == 0
   ```

   If `tests/test_example_outputs.py` does not exist, create it with this shape.
   Do not weaken the assertion to `in`, `startswith`, or a stripped comparison.

6. **Validate.** Run the focused tests, then the full checks from `AGENTS.md`:

   ```bash
   uv run pytest tests/test_example_outputs.py tests/test_examples.py
   uv run pytest
   uv run ruff format
   uv run ruff format --check
   uv run ruff check
   uv run ty check
   ```

   Report any failure instead of changing the expected output to match broken
   behavior.

## Notes

- Use this skill for features that can be demonstrated by a valid program. If the
  feature is an error diagnostic, put it in `tests/test_errors.py` instead; an
  `examples/` program must run cleanly.
- Keep the example and its expected output in sync. If the example changes, rerun
  it and update the expected string from the new output.
