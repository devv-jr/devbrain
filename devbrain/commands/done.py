import typer
from ..core import brain
from ..ui import output

app = typer.Typer()

@app.command()
def done(
    id: int = typer.Argument(..., help="ID de la idea a marcar como completada")
):
    """
    Marca una idea como completada.
    """
    ok = brain.complete_entry(id)
    if ok:
        output.show_success(f"Entrada {id} marcada como completada ✓")
    else:
        output.show_error(f"No existe ninguna entrada con id {id}")

if __name__ == "__main__":
    app()