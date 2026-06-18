import typer
from pathlib import Path
from rich.console import Console

from autowiki.core.db import StateManager, init_workspace
from autowiki.mcp.server import start_mcp_server

app = typer.Typer()
console = Console()

@app.command()
def init(workspace: str = "."):
    """
    Ініціалізує структуру AutoWiki у вказаній директорії.
    """
    workspace_path = init_workspace(workspace)
    console.print(f"[bold green]✓ AutoWiki ініціалізовано у {workspace_path}[/bold green]")
    console.print("Створені директорії: /inbox, /wiki, /archive, /.autowiki")

@app.command()
def start():
    """
    Запускає MCP-сервер AutoWiki (stdio).
    Для підключення з Cursor, Claude Desktop тощо.
    """
    start_mcp_server()

if __name__ == "__main__":
    app()
