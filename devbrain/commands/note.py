import typer
from typing import List
from ..core import brain
from ..ui import output

app = typer.Typer()

@app.command()
def add(
    text: str,
    tags: List[str] = typer.Option([], "--tags", "-t", help="Etiquetas para la nota")
):
    """
    Agrega una nueva nota.
    """
    # Llama a la lógica de negocio
    brain.add_entry("note", text, tags)
    
    # Muestra el mensaje de éxito
    output.show_success(f'Nota guardada: "{text}"')

if __name__ == "__main__":
    app()