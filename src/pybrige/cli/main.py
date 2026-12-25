from __future__ import annotations

import re
import shutil
import subprocess
import sys
from importlib.metadata import version as pkg_version
from importlib.util import find_spec
from pathlib import Path
from typing import Annotated

import typer

app = typer.Typer(help="Automação para projetos Python.")


def _fail(msg: str) -> None:
    typer.secho(f"Erro: {msg}", err=True, fg=typer.colors.RED)
    raise typer.Exit(code=1)


def _run(module: str, *args: str) -> None:
    if find_spec(module) is None:
        _fail(f'falta "{module}". Instale com: pip install "pybrige[cli]"')
    result = subprocess.run([sys.executable, "-m", module, *args])
    if result.returncode != 0:
        raise typer.Exit(code=result.returncode)


def _show_version(value: bool) -> None:
    if value:
        typer.echo(f"pybrige CLI Version: {pkg_version('pybrige')}")
        raise typer.Exit()


@app.callback()
def main(
    version: Annotated[
        bool,
        typer.Option("--version", "-v", callback=_show_version, is_eager=True),
    ] = False,
):
    """Automação para projetos Python."""


@app.command()
def build(
    clean: Annotated[bool, typer.Option("--clean", "-c", help="Apaga dist/ antes.")] = False,
):
    """Constrói wheel e sdist do projeto."""
    if not Path("pyproject.toml").exists():
        _fail("não há pyproject.toml nesta pasta.")
    if clean:
        shutil.rmtree("dist", ignore_errors=True)
    _run("build")


@app.command()
def upload(
    repo: Annotated[str, typer.Option("--repo", "-r", help="pypi ou testpypi.")] = "testpypi",
    dry_run: Annotated[bool, typer.Option("--dry-run", help="Só verifica.")] = False,
):
    """Envia os pacotes de dist/ para TestPyPI ou PyPI."""
    if repo not in {"pypi", "testpypi"}:
        _fail("--repo deve ser 'pypi' ou 'testpypi'.")
    files = [str(f) for f in sorted(Path("dist").glob("*")) if f.name.endswith((".whl", ".tar.gz"))]
    if not files:
        _fail("dist/ não tem pacotes. Execute: pybrige build")
    _run("twine", "check", *files)
    if not dry_run:
        _run("twine", "upload", "--repository", repo, *files)


@app.command("version")
def bump_version(part: Annotated[str, typer.Argument(help="patch, minor ou major")] = "patch"):
    """Incrementa a versão no pyproject.toml."""
    if part not in {"patch", "minor", "major"}:
        _fail("use 'patch', 'minor' ou 'major'.")
    path = Path("pyproject.toml")
    if not path.exists():
        _fail("não há pyproject.toml nesta pasta.")
    text = path.read_text(encoding="utf-8")
    match = re.search(r'^version\s*=\s*"(\d+)\.(\d+)\.(\d+)"', text, re.M)
    if not match:
        _fail('não encontrei version = "X.Y.Z".')
    major, minor, patch = map(int, match.groups())
    if part == "major":
        major, minor, patch = major + 1, 0, 0
    elif part == "minor":
        minor, patch = minor + 1, 0
    else:
        patch += 1
    new = f"{major}.{minor}.{patch}"
    text = text[: match.start()] + f'version = "{new}"' + text[match.end() :]
    path.write_text(text, encoding="utf-8")
    typer.echo(f"Nova versão: {new}")


if __name__ == "__main__":
    app()
