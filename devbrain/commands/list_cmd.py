import typer
from typing import List, Optional
from ..core import brain
from ..ui import output

app = typer.Typer()

@app.command()
def show(
    type: Optional[str] = typer.Option(None, "--type", "-t", help="Filtra por tipo (idea, note, task, bug)")
):
    """
    Lista las entradas existentes, filtradas por tipo si se especifica.
    """
    # Llama a la lógica de negocio
    entries = brain.list_entries(type=type)

    # Muestra el mensaje de éxito
    output.show_table(entries)

if __name__ == "__main__":
    app()