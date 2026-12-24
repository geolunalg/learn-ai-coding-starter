"""Exact stdout for example programs that demonstrate specific language features."""

from pathlib import Path

import pytest

from sloperator.runner import run_source

EXAMPLES = Path(__file__).resolve().parent.parent / "examples"

EXPECTED_OUTPUTS = {
    "countdown": "3\n2\n1\nliftoff\n",
    "equality": "✅\n❌\n❌\n",
    "short-circuit": "❌\n✅\n",
}


@pytest.mark.parametrize(("name", "expected"), EXPECTED_OUTPUTS.items())
def test_example_output(name: str, expected: str):
    source = (EXAMPLES / f"{name}.slop").read_text(encoding="utf-8")
    result = run_source(source)

    assert result.stdout == expected
    assert result.stderr == ""
    assert result.exit_code == 0
