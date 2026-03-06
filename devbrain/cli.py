import typer
from .commands import idea
from .commands import bug
from .commands import note
from .commands import task
from .commands import list_cmd

app = typer.Typer(help="🧠 Devbrain — tu segunda memoria")

app.add_typer(idea.app, name="idea", help="Gestiona ideas")
app.add_typer(bug.app, name="bug", help="Gestiona bugs")
app.add_typer(note.app, name="note", help="Gestiona notas")
app.add_typer(task.app, name="task", help="Gestiona tareas")
app.add_typer(list_cmd.app, name="list", help="Lista todas tus entradas")

if __name__ == "__main__":
    app()