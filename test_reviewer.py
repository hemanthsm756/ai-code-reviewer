from reviewer import static_checks


def test_finds_problems():
    code = "def f(x=[]):\n    try:\n        eval('1')\n    except:\n        pass\n"
    assert len(static_checks(code)) == 3


def test_clean_code():
    assert static_checks("def add(a, b):\n    return a + b\n") == []


def test_syntax_error():
    assert "syntax error" in static_checks("def (:")[0]
