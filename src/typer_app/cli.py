"""Typer-based CLI entry point for the typer_app package."""

from __future__ import annotations

import typer

app = typer.Typer(help="Simple CLI exposing question and solution commands.")


@app.command("get_question")
def get_question() -> None:
    """Return the pre-defined question."""
    typer.echo("success")


@app.command("get_solution")
def get_solution() -> None:
    """Return the pre-defined solution."""
    typer.echo("success")


def main() -> None:
    """Invoke the Typer app."""
    app()


if __name__ == "__main__":
    main()

