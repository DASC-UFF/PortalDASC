#!/usr/bin/env python3
"""Ativa o pre-commit em um clone confiável. Distribua somente este arquivo."""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
from collections.abc import Sequence
from pathlib import Path
from typing import Protocol


class CommandRunner(Protocol):
    """Interface isolada para execução de comandos externos."""

    def run(self, args: Sequence[str], cwd: Path) -> subprocess.CompletedProcess[str]:
        """Executa um processo externo e retorna seu resultado."""


class SubprocessRunner:
    """Implementação padrão de CommandRunner usando subprocess."""

    def run(self, args: Sequence[str], cwd: Path) -> subprocess.CompletedProcess[str]:
        """Executa um comando capturando stdout e stderr.

        Exemplo:
            SubprocessRunner().run(["git", "status"], Path("."))
        """
        return subprocess.run(
            list(args), cwd=cwd, text=True, capture_output=True, check=False
        )


def find_pre_commit_binary(home: Path | None = None) -> str | None:
    """Localiza o executável pre-commit no PATH ou em ~/.local/bin (Linux/Windows). Exemplo: find_pre_commit_binary()."""
    found = shutil.which("pre-commit")
    if found:
        return found
    base = (home or Path.home()) / ".local" / "bin"
    for name in ("pre-commit", "pre-commit.exe"):
        candidate = base / name
        if candidate.is_file():
            return str(candidate)
    return None


def _checked(runner: CommandRunner, root: Path, *args: str) -> str:
    result = runner.run(args, root)
    if result.returncode:
        reason = result.stderr.strip() or result.stdout.strip()
        raise ValueError(f"{args!r} retornou {result.returncode}, esperado 0. {reason}")
    return result.stdout.strip()


def _verify_clone(root: Path, runner: CommandRunner) -> Path:
    config = root / ".pre-commit-config.yaml"
    if not (root / ".git").exists() or not config.is_file() or config.is_symlink():
        raise ValueError(
            f"{root}: esperada raiz Git com {config.name} regular preparado pelo DevOps."
        )
    _checked(runner, root, "git", "ls-files", "--error-unmatch", "--", config.name)
    paths = (config.name, ".gitleaks.toml")
    changes = _checked(
        runner,
        root,
        "git",
        "--no-optional-locks",
        "status",
        "--porcelain",
        "--",
        *paths,
    )
    if changes:
        raise ValueError(f"{changes!r}: esperadas configurações sem alterações locais.")
    location = _checked(
        runner, root, "git", "rev-parse", "--git-path", "hooks/pre-commit"
    )
    return root / location


def install_clone(
    root: Path,
    runner: CommandRunner,
    dry_run: bool,
    preload: bool,
    binary: str | None = None,
) -> str:
    """Ativa as regras do clone confiável. Exemplo: install_clone(root, runner, False, True)."""
    hook = _verify_clone(root, runner)
    exe = binary or find_pre_commit_binary()
    if not exe:
        raise ValueError(
            "pre-commit ausente. Esperado no PATH. Instale com uv tool install pre-commit."
        )
    if dry_run:
        return f"[dry-run] validar configuração e instalar {hook} (preparar ambientes: {preload})"
    activate_hook(root, runner, exe, preload)
    if not hook.is_file() or not os.access(hook, os.X_OK):
        raise ValueError(f"{hook}: esperado hook executável após a instalação.")
    return f"[ok] Hook instalado em {hook}"


def activate_hook(root: Path, runner: CommandRunner, exe: str, preload: bool) -> None:
    """Instala também em projetos recém-preparados. Exemplo: activate_hook(root, runner, exe, False)."""
    _checked(runner, root, exe, "validate-config")
    if preload:
        try:
            _checked(runner, root, exe, "install-hooks")
        except ValueError as exc:
            raise ValueError(
                f"{exc} Confira a rede ou adie o preparo com --skip-install-hooks."
            ) from exc
    _checked(runner, root, exe, "install", "--hook-type", "pre-commit")


def _arguments(argv: Sequence[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?", default=".", type=Path)
    parser.add_argument("--dry-run", action="store_true", help="Simular sem instalar")
    parser.add_argument(
        "--skip-install-hooks",
        action="store_true",
        help="Preparar ambientes no primeiro commit",
    )
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    """Ativa o hook no clone. Exemplo: main([".", "--dry-run"])."""
    args = _arguments(argv)
    try:
        root = args.path.expanduser().resolve()
        print(
            install_clone(
                root, SubprocessRunner(), args.dry_run, not args.skip_install_hooks
            )
        )
        return 0
    except (ValueError, OSError) as exc:
        print(f"Erro: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
