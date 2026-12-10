from sloperator.lexer import tokenize
from sloperator.parser import parse
from sloperator.parser.ast import Call, ExprStmt, Literal, Variable
from sloperator.runner import run_source

SOURCE = """clanker add(left, right) {
    ship left + right✨
}
hallucinate(add(1, 2))✨"""


def test_call_as_direct_argument_to_another_call():
    program = parse(tokenize(SOURCE))
    assert len(program) == 2
    assert isinstance(program[1], ExprStmt)

    outer = program[1].expression
    assert isinstance(outer, Call)
    assert isinstance(outer.callee, Variable) and outer.callee.name.lexeme == "hallucinate"

    (argument,) = outer.arguments
    assert isinstance(argument, Call)
    assert isinstance(argument.callee, Variable) and argument.callee.name.lexeme == "add"
    left, right = argument.arguments
    assert isinstance(left, Literal) and left.value == 1
    assert isinstance(right, Literal) and right.value == 2

    result = run_source(SOURCE)
    assert (result.stdout, result.stderr, result.exit_code) == ("3\n", "", 0)
