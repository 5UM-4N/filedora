"""Typer application for the ``filedora`` command.

Milestone 0: every subcommand is a stub that reports it is not implemented yet.
"""

from typing import Annotated

import typer

from filedora import __version__

EXIT_INTERNAL_ERROR = 1

app = typer.Typer(
    name="filedora",
    help="Find files in folders you approve, using a local model.",
    no_args_is_help=True,
    add_completion=False,
)
folders_app = typer.Typer(help="Manage approved folders.", no_args_is_help=True)
app.add_typer(folders_app, name="folders")


def _not_implemented(command: str) -> None:
    typer.echo(f"filedora {command}: not implemented yet", err=True)
    raise typer.Exit(code=EXIT_INTERNAL_ERROR)


def _version_callback(value: bool) -> None:
    if value:
        typer.echo(f"filedora {__version__}")
        raise typer.Exit()


@app.callback()
def root(
    version: Annotated[
        bool,
        typer.Option(
            "--version",
            callback=_version_callback,
            is_eager=True,
            help="Show the version and exit.",
        ),
    ] = False,
) -> None:
    """Find files in folders you approve, using a local model."""


@folders_app.command("add")
def folders_add(path: str) -> None:
    """Validate and approve a folder."""
    _not_implemented("folders add")


@folders_app.command("list")
def folders_list() -> None:
    """Show approved folders."""
    _not_implemented("folders list")


@folders_app.command("remove")
def folders_remove(path: str) -> None:
    """Revoke a folder, even if it no longer exists."""
    _not_implemented("folders remove")


@app.command()
def search(
    query: str,
    json_output: Annotated[bool, typer.Option("--json", help="Print JSON.")] = False,
) -> None:
    """Plain keyword search, with no model."""
    _not_implemented("search")


@app.command()
def ask(
    question: str,
    json_output: Annotated[bool, typer.Option("--json", help="Print JSON.")] = False,
    verbose: Annotated[bool, typer.Option("--verbose", help="Show tool steps.")] = False,
    model: Annotated[str | None, typer.Option("--model", help="Model name.")] = None,
) -> None:
    """Ask the agent to find files."""
    _not_implemented("ask")


@app.command()
def doctor() -> None:
    """Check config, folders, Ollama and the model."""
    _not_implemented("doctor")


def main() -> None:
    app()
