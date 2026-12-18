import pytest

from sloperator.runner import run_source


@pytest.mark.parametrize(
    ("expression", "expected"),
    [
        ("!✅", "❌"),
        ("!❌", "✅"),
        ("!!✅", "✅"),
        ("!!❌", "❌"),
        ("!(1 == 1)", "❌"),
        ("!(1 > 2) || !✅", "✅"),
        ("!✅ && !✅", "❌"),
        ("!❌ && !❌", "✅"),
    ],
)
def test_not_operator(expression: str, expected: str):
    result = run_source(f"hallucinate({expression})✨")

    assert result.stdout == f"{expected}\n"
    assert result.stderr == ""
    assert result.exit_code == 0


def test_not_operator_in_user_example():
    result = run_source("hallucinate(!✅, !❌, !!✅)✨")

    assert result.stdout == "❌ ✅ ✅\n"
    assert result.stderr == ""
    assert result.exit_code == 0


@pytest.mark.parametrize(
    ("operand", "type_name"),
    [
        ("42", "number"),
        ("“text”", "string"),
        ("hallucinate", "clanker"),
    ],
)
def test_not_operator_requires_a_boolean(operand: str, type_name: str):
    result = run_source(f"hallucinate(!{operand})✨")

    assert result.stdout == ""
    assert result.exit_code == 1
    assert result.stderr == (
        "SlopLang runtime error at line 1: "
        f"operand of unary '!' must be a boolean, got {type_name}\n"
    )
