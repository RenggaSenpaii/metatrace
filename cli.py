import typer

from typing import Optional

from rich.console import Console
from rich.table import Table
from rich.panel import Panel

from parsers.exif_parser import (
    extract_metadata,
    extract_gps
)

from parsers.pdf_parser import (
    extract_pdf_metadata
)

from parsers.hash_parser import (
    calculate_hashes
)

from parsers.ioc_parser import (
    extract_iocs
)

from parsers.docx_parser import (
    extract_docx_metadata
)

from reports.html_report import (
    export_metadata_report
)

app = typer.Typer(
    no_args_is_help=True
)

console = Console()


@app.command()
def analyze(
    image: str = typer.Argument(...),
    output: Optional[str] = typer.Option(
        None,
        "--output",
        "-o"
    )
):

    console.print(
        "\n[bold cyan]MetaTrace EXIF Analyzer[/bold cyan]\n"
    )

    metadata = extract_metadata(
        image
    )

    gps = extract_gps(
        image
    )

    if gps:

        console.print(
            Panel(
                f"Latitude : {gps['latitude']}\nLongitude: {gps['longitude']}",
                title="GPS Information",
                border_style="green"
            )
        )

    else:

        console.print(
            "[bold red][-] No GPS metadata found[/bold red]\n"
        )

    table = Table(
        show_header=True,
        header_style="bold cyan",
        expand=True,
        show_lines=True
    )

    table.add_column(
        "Tag",
        style="yellow"
    )

    table.add_column(
        "Value",
        style="white",
        overflow="fold"
    )

    for item in metadata:

        table.add_row(
            item["tag"],
            item["value"]
        )

    console.print(table)

    if output:

        export_metadata_report(
            output,
            metadata,
            gps
        )

        console.print(
            f"\n[bold green][+] Report saved to {output}[/bold green]"
        )


@app.command()
def pdf(
    file: str = typer.Argument(...),
    output: Optional[str] = typer.Option(
        None,
        "--output",
        "-o"
    )
):

    console.print(
        "\n[bold red]MetaTrace PDF Metadata Parser[/bold red]\n"
    )

    results = extract_pdf_metadata(
        file
    )

    table = Table(
        show_header=True,
        header_style="bold red",
        expand=True,
        show_lines=True
    )

    table.add_column(
        "Tag",
        style="yellow"
    )

    table.add_column(
        "Value",
        style="white",
        overflow="fold"
    )

    for item in results:

        table.add_row(
            item["tag"],
            item["value"]
        )

    console.print(table)

    if output:

        export_metadata_report(
            output,
            results,
            None
        )

        console.print(
            f"\n[bold green][+] PDF report saved to {output}[/bold green]"
        )


@app.command()
def hash(
    file: str = typer.Argument(...)
):

    console.print(
        "\n[bold green]MetaTrace File Hash Analyzer[/bold green]\n"
    )

    hashes = calculate_hashes(
        file
    )

    table = Table(
        show_header=True,
        header_style="bold green",
        expand=True,
        show_lines=True
    )

    table.add_column(
        "Algorithm",
        style="yellow"
    )

    table.add_column(
        "Hash",
        style="white",
        overflow="fold"
    )

    for algorithm, value in hashes.items():

        table.add_row(
            algorithm,
            value
        )

    console.print(table)


@app.command()
def ioc(
    file: str = typer.Argument(...)
):

    console.print(
        "\n[bold magenta]MetaTrace IOC Extractor[/bold magenta]\n"
    )

    results = extract_iocs(
        file
    )

    for category, values in results.items():

        panel_content = "\n".join(values)

        if not panel_content:

            panel_content = "No results"

        console.print(

            Panel(
                panel_content,
                title=category.upper(),
                border_style="magenta"
            )
        )


@app.command()
def docx(
    file: str = typer.Argument(...),
    output: Optional[str] = typer.Option(
        None,
        "--output",
        "-o"
    )
):

    console.print(
        "\n[bold blue]MetaTrace DOCX Metadata Parser[/bold blue]\n"
    )

    results = extract_docx_metadata(
        file
    )

    table = Table(
        show_header=True,
        header_style="bold blue",
        expand=True,
        show_lines=True
    )

    table.add_column(
        "Tag",
        style="yellow"
    )

    table.add_column(
        "Value",
        style="white",
        overflow="fold"
    )

    for item in results:

        table.add_row(
            item["tag"],
            item["value"]
        )

    console.print(table)

    if output:

        export_metadata_report(
            output,
            results,
            None
        )

        console.print(
            f"\n[bold green][+] DOCX report saved to {output}[/bold green]"
        )


if __name__ == "__main__":
    app()