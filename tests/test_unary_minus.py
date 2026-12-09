import pytest

from sloperator.runner import run_source


@pytest.mark.parametrize("operand", ["✅", "❌"])
def test_unary_minus_rejects_booleans(operand: str):
    """Regression test: booleans must not be coerced into numbers.

    ``bool`` is a subclass of ``int`` in Python, so an ``isinstance``
    check against ``int`` alone would silently accept ✅ and ❌ as
    numbers. This pins the runtime error instead.
    """
    result = run_source(f"hallucinate(-{operand})✨")

    assert result.stdout == ""
    assert result.exit_code == 1
    assert result.stderr == (
        "SlopLang runtime error at line 1: operand of unary '-' must be a number, got boolean\n"
    )
