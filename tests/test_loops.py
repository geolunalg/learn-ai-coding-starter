from sloperator.runner import run_source


def test_ralph_false_condition_does_not_run_body():
    """Regression: `ralph ❌` used to execute the loop body once before checking the condition."""
    result = run_source(
        """ralph ❌ {
    hallucinate(“never”)✨
}"""
    )

    assert result.stdout == ""
    assert result.stderr == ""
    assert result.exit_code == 0
