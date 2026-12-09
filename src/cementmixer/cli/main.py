"""Entry point of the ``cementmixer`` command.

The command currently offers ``--version`` and ``--help`` only. Stage subcommands
(``cementmixer <stage> --project <dir>``; ARCH.md, section 5) are added together with
the modules they run.
"""

import argparse
from collections.abc import Sequence

from cementmixer import __version__


def build_parser() -> argparse.ArgumentParser:
    """Build the top-level argument parser of the ``cementmixer`` command.

    Kept separate from :func:`main` so that tests can inspect the parser without
    running the command.

    Returns
    -------
    argparse.ArgumentParser
        Parser with the program name ``cementmixer`` and the ``--version`` option.
    """
    parser = argparse.ArgumentParser(
        prog="cementmixer",
        description="Structured extraction and retrieval over collections of research papers.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the ``cementmixer`` command.

    Parameters
    ----------
    argv : Sequence[str] or None, optional
        Command-line arguments without the program name. ``None`` (the default)
        reads them from ``sys.argv``.

    Returns
    -------
    int
        Exit code: 0 on success.

    Raises
    ------
    SystemExit
        Raised by :mod:`argparse` with code 0 for ``--version`` and ``--help``,
        and with code 2 for arguments it does not recognise.

    Notes
    -----
    As long as there are no subcommands, a call without arguments prints the help
    text and succeeds.
    """
    parser = build_parser()
    parser.parse_args(argv)
    parser.print_help()
    return 0
