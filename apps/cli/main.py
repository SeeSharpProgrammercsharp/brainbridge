#!/usr/bin/env python3
import json
import sys
from pathlib import Path
from typing import Optional

import httpx
import typer

app = typer.Typer(name="brainbridge", help="BrainBridge — Universal AI Memory CLI")

CONFIG_PATH = Path.home() / ".brainbridge" / "config.json"


def _load_config() -> dict:
    return json.loads(CONFIG_PATH.read_text()) if CONFIG_PATH.exists() else {}


def _save_config(config: dict) -> None:
    CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)
    CONFIG_PATH.write_text(json.dumps(config, indent=2))


def _get_headers() -> dict:
    config = _load_config()
    token = config.get("token") or config.get("api_key")
    if not token:
        typer.echo("Not authenticated. Run: brainbridge login", err=True)
        raise typer.Exit(1)
    return {"Authorization": f"Bearer {token}"}


def _gateway() -> str:
    return _load_config().get("gateway_url", "http://localhost:8000")


@app.command()
def login(
    email: str = typer.Option(..., prompt=True),
    password: str = typer.Option(..., prompt=True, hide_input=True),
    gateway: str = typer.Option("http://localhost:8000", "--gateway"),
):
    """Authenticate and store credentials locally."""
    resp = httpx.post(f"{gateway}/auth/login", json={"email": email, "password": password})
    data = resp.json()
    if "access_token" not in data:
        typer.echo(f"Login failed: {data}", err=True)
        raise typer.Exit(1)
    _save_config({"token": data["access_token"], "gateway_url": gateway})
    typer.echo("Logged in successfully.")


@app.command()
def remember(
    content: Optional[str] = typer.Argument(None, help="Content to save (or pipe via stdin)"),
    project_id: str = typer.Option(..., "--project", "-p"),
    file: Optional[Path] = typer.Option(None, "--file", "-f"),
):
    """Save content to memory."""
    if file:
        content = file.read_text()
    elif not content:
        content = sys.stdin.read()

    resp = httpx.post(
        f"{_gateway()}/memory/remember",
        headers=_get_headers(),
        json={"project_id": project_id, "content": content},
    )
    data = resp.json()
    typer.echo(f"Saved: {data.get('id')}")


@app.command()
def recall(
    query: str = typer.Argument(..., help="What to recall"),
    project_id: str = typer.Option(..., "--project", "-p"),
    raw: bool = typer.Option(False, "--raw", help="Print raw JSON"),
):
    """Retrieve relevant memories."""
    resp = httpx.post(
        f"{_gateway()}/memory/recall",
        headers=_get_headers(),
        json={"project_id": project_id, "query": query},
    )
    data = resp.json()
    if raw:
        typer.echo(json.dumps(data, indent=2))
    else:
        typer.echo(data.get("context") or "No memories found.")


@app.command()
def projects():
    """List your projects."""
    resp = httpx.get(f"{_gateway()}/projects/", headers=_get_headers())
    items = resp.json()
    if not items:
        typer.echo("No projects yet. Create one with: brainbridge create-project")
        return
    for p in items:
        typer.echo(f"{p['id']}  {p['name']}")


@app.command("create-project")
def create_project(
    name: str = typer.Argument(...),
    description: Optional[str] = typer.Option(None, "--desc"),
):
    """Create a new project."""
    resp = httpx.post(
        f"{_gateway()}/projects/",
        headers=_get_headers(),
        json={"name": name, "description": description},
    )
    p = resp.json()
    typer.echo(f"Created: {p['id']}  {p['name']}")


if __name__ == "__main__":
    app()
