"""Unit tests for CLI argument parsing and formatting."""

from unittest.mock import Mock

from click.testing import CliRunner

from my_backend.scripts import my_backend_script


def test_cli_parsing_and_formatting(monkeypatch):
    """Test CLI independently of statistical calculations."""
    mock_stats = Mock(return_value={"Count": 2, "Mean": 2.5})

    monkeypatch.setattr(my_backend_script, "descriptive_stats", mock_stats)

    result = CliRunner().invoke(
        my_backend_script.my_backend_cli,
        ["--numbers", "1,4"],
    )

    mock_stats.assert_called_once_with([1.0, 4.0])

    assert result.exit_code == 0
    assert result.output.splitlines() == [
        "Count: 2",
        "Mean: 2.50",
    ]
