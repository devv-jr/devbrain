import typer
from ..core import brain
from ..ui import output

app = typer.Typer()

@app.command()
def search(
    query: str = typer.Argument(..., help="Término de búsqueda")
):
    """
    Busca una idea.
    """
    entries = brain.search_entries(query)
    output.show_table(entries)

if __name__ == "__main__":
    app()