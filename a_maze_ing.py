#!/usr/bin/env python3
"""Punto de entrada de la aplicación A-Maze-ing."""
import sys
from pathlib import Path
from typing import Sequence
from config import AppConfig
from controllers import AppController
from errors import ConfigError, MazeError


PROJECT_ROOT_PATH: Path = Path(__file__).resolve().parent
DEFAULT_CONFIG: Path = PROJECT_ROOT_PATH / "config" / "config.txt"


def _config_path(arguments: Sequence[str]) -> Path:
    """Resuelve la ruta de configuración indicada por el usuario."""
    return DEFAULT_CONFIG if not arguments else Path(arguments[0])


def main(argv: Sequence[str] | None = None) -> int:
    """Ejecuta la aplicación y devuelve el código de salida."""
    arguments = list(sys.argv[1:] if argv is None else argv)
    if len(arguments) > 1:
        print("Usage: python3 a_maze_ing.py [config.txt]", file=sys.stderr)
    try:
        AppController(
            AppConfig.from_file(_config_path(arguments))
        ).run_app()
    except ConfigError as error:
        print(f"Error de configuración: {error}", file=sys.stderr)
    except MazeError as error:
        print(f"Error del laberinto: {error}", file=sys.stderr)
    except OSError as error:
        print(f"Error de entrada/salida: {error}", file=sys.stderr)
    except ValueError as error:
        print(f"Error de valor: {error}", file=sys.stderr)
    except Exception as error:
        print(f"Error inesperado: {error}", file=sys.stderr)
    except KeyboardInterrupt:
        print(
            "\nExecution interrupted by user. Exiting ...", file=sys.stderr,
        )
    else:
        return 0
    return 1

if __name__ == "__main__":
    sys.exit(main())
