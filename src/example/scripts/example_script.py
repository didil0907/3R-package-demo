"""CLI script for the example package."""

import click

from example.demo_module import build_pyramid


@click.command()
@click.option(
    "--height",
    default=5,
    type=int,
    help="Height of the star pyramid.",
)
@click.version_option()
def example_cli(height: int) -> None:
    """Example script. This function is referenced in setup.cfg."""
    click.echo(build_pyramid(height))
