from rich.console import Console
from rich.table import Table

console = Console()   # ← instancia global, minúscula

def show_success(message):
    console.print(f"[green]✓[/green] {message}")

def show_table(entries):
    if not entries:
        console.print("[yellow]No hay entradas.[/yellow]")
    else:
        table = Table(title="Resultados")
        table.add_column("ID", justify="right", style="cyan", no_wrap=True)
        table.add_column("Tipo", style="magenta")
        table.add_column("Texto", justify="right", style="green")
        table.add_column("Tags", style="blue")
        table.add_column("Fecha", style="yellow")
        table.add_column("Estado", style="green")

        for entry in entries:
            table.add_row(str(entry.id), entry.type, entry.text, ", ".join(entry.tags), entry.created_at[:10], "✓" if entry.completed else "☐")

        console.print(table)

def show_error(message):
    console.print(f"[red]✗[/red] {message}")