from helix_poc_aire import greet


def test_greet_returns_expected_message() -> None:
    assert greet("AIRE") == "Hello, AIRE!"
