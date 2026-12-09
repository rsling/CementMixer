"""Unit tests for :mod:`cementmixer.cli.main`."""

import pytest

from cementmixer import __version__
from cementmixer.cli import main
from cementmixer.cli.main import build_parser


def test_parser_program_name() -> None:
    """The parser reports the command name, not the name of the test runner."""
    assert build_parser().prog == "cementmixer"


def test_version_prints_package_version(capsys: pytest.CaptureFixture[str]) -> None:
    """``--version`` prints the program name with the package version and exits with 0."""
    with pytest.raises(SystemExit) as excinfo:
        main(["--version"])
    assert excinfo.value.code == 0
    assert capsys.readouterr().out.strip() == f"cementmixer {__version__}"


def test_no_arguments_prints_help(capsys: pytest.CaptureFixture[str]) -> None:
    """A call without arguments prints the help text and returns 0."""
    assert main([]) == 0
    assert capsys.readouterr().out.startswith("usage: cementmixer")


def test_unknown_option_is_rejected(capsys: pytest.CaptureFixture[str]) -> None:
    """An unknown option ends with exit code 2 and an error on standard error."""
    with pytest.raises(SystemExit) as excinfo:
        main(["--no-such-option"])
    assert excinfo.value.code == 2
    assert "unrecognized arguments" in capsys.readouterr().err
