import pytest

from sloperator.runner import run_source


def test_string_addition_with_empty_strings_and_unicode():
    source = """hallucinate(“” + “slop”)✨
— slop
hallucinate(“slop” + “”)✨
— slop

hallucinate(“café” + “✨”)✨
— café✨"""
    result = run_source(source)
    assert result.stdout == "slop\nslop\ncafé✨\n"
    assert result.stderr == ""
    assert result.exit_code == 0


@pytest.mark.parametrize(
    ("expression", "expected"),
    [
        ("“” + “”", ""),
        ("“” + “slop”", "slop"),
        ("“slop” + “”", "slop"),
        ("“slop” + “lang”", "sloplang"),
        ("“café” + “✨”", "café✨"),
    ],
)
def test_string_addition(expression: str, expected: str):
    result = run_source(f"hallucinate({expression})✨")
    assert result.stdout == f"{expected}\n"
    assert result.stderr == ""
    assert result.exit_code == 0
