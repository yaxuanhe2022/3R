"""Integration tests for the statistics CLI."""

from click.testing import CliRunner

from my_backend.scripts.my_backend_script import my_backend_cli


def test_statistics_cli():
    """Test the complete statistics command."""
    result = CliRunner().invoke(my_backend_cli, ["--numbers", "1,2,3"])

    assert result.exit_code == 0
    assert "Count: 3" in result.output
    assert "Mean: 5.00" in result.output
    assert "Median: 2.00" in result.output
    assert "Std: 1.00" in result.output
    assert "Min: 1.00" in result.output
    assert "Max: 3.00" in result.output
    assert "Variance: 1.00" in result.output


def test_invalid_cli_input():
    """Test invalid input through the CLI."""
    result = CliRunner().invoke(my_backend_cli, ["--numbers", "1"])

    assert result.exit_code != 0
    assert "At least two numbers" in result.output
