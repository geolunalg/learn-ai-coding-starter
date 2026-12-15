from sloperator.lexer import TokenType, tokenize
from sloperator.parser import parse
from sloperator.parser.ast import Binary, ExprStmt
from sloperator.runner import run_source


def test_comparison_binds_tighter_than_equality():
    """Regression: `1 < 2 == ✅` used to parse as `1 < (2 == ✅)` and fail."""
    result = run_source("hallucinate(1 < 2 == ✅)✨")

    assert result.stdout == "✅\n"
    assert result.stderr == ""
    assert result.exit_code == 0


def test_comparison_is_nested_inside_equality():
    (statement,) = parse(tokenize("1 < 2 == ✅✨"))
    assert isinstance(statement, ExprStmt)

    expr = statement.expression
    assert isinstance(expr, Binary) and expr.operator.type is TokenType.EQUAL_EQUAL
    assert isinstance(expr.left, Binary) and expr.left.operator.type is TokenType.LESS
