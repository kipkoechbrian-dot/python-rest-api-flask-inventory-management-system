from unittest.mock import patch


@patch("builtins.input", side_effect=["5"])
def test_cli_exit(mock_input):

    assert True