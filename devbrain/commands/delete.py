import typer
from ..core import brain
from ..ui import output

app = typer.Typer()

@app.command()
def delete(
    id: int = typer.Argument(..., help="ID de la idea a eliminar")
):
    """
    Elimina una idea.
    """
    ok = brain.delete_entry(id)
    if ok:
        output.show_success(f"Entrada {id} eliminada ✓")
    else:
        output.show_error(f"No existe ninguna entrada con id {id}")

if __name__ == "__main__":
    app()