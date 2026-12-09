# The `cementmixer` command

`cementmixer` is the single command of CEMENT MIXER. Every stage of the pipeline will be a subcommand that is run against a project directory:

```bash
cementmixer <stage> --project <dir>
```

**No stage is implemented yet.** At present the command only reports its version and prints its help text. This page grows with every stage that is added; the order is in the [roadmap](../roadmap.md).

## Usage

```bash
cementmixer --version
cementmixer --help
```

| Option | Effect |
|---|---|
| `--version` | Prints `cementmixer` and the installed version, then exits. |
| `-h`, `--help` | Prints the help text, then exits. |

Called without arguments, the command prints the help text.

## Exit codes

| Code | Meaning |
|---|---|
| 0 | Success. |
| 2 | The arguments were not understood. The reason is printed on standard error. |
