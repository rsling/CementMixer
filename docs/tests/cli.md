# Tests for `cli`

Covers the module `cementmixer.cli.main` and the package attribute `cementmixer.__version__`, which the command reports.

## Unit tests

`tests/cli/test_main.py` calls `main()` and `build_parser()` directly in the test process. No subprocess is started and nothing is read from `sys.argv`: every test passes its arguments as a list. Output is captured with pytest's `capsys` fixture. Where `argparse` ends the command itself, the test expects `SystemExit` and checks its code.

| Test | What it establishes |
|---|---|
| `test_parser_program_name` | The parser is named `cementmixer`, independent of how the process was started. |
| `test_version_prints_package_version` | `--version` prints `cementmixer <version>` on standard output and exits with 0. |
| `test_no_arguments_prints_help` | Without arguments, `main()` prints the usage text and returns 0. |
| `test_unknown_option_is_rejected` | An unknown option exits with 2 and reports `unrecognized arguments` on standard error. |

`tests/test_package.py`:

| Test | What it establishes |
|---|---|
| `test_version_matches_distribution` | `cementmixer.__version__` equals the version of the installed distribution, so the version is stated in one place only (`pyproject.toml`). |

## Not covered

The installed console script (`cementmixer` on the shell path) is not started by a test. That `cementmixer.cli:main` resolves is covered indirectly: the tests import `main` from `cementmixer.cli`, the same name the entry point uses.

## Integration tests

None. The command does not touch a project yet.
