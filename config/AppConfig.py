"""Carga y validación del fichero de configuración."""
from __future__ import annotations
from enum import StrEnum
from pathlib import Path
from typing import (
    Any, Final, Optional, override
)
from pydantic import (
    BaseModel, Field, ConfigDict,
    model_validator, ValidationError
)
from ..themes import (
    MazeThemeEnum, MazeRendererEnum,
    MAZE_THEMES, DEFAULT_MAZE_THEME,
    MAZE_RENDERERS, DEFAULT_MAZE_RENDERER
)


class MazeAlgorithmGen(StrEnum):
    DFS_ALGORITHM = "dfs"
    HUNT_AND_KILL_ALGORITHM = "hunt_and_kill"
    #RECURSIVE_BACKTRACKER_ALGORITHM = "recursive_backtracker"


class MazeAlgorithmSolv(StrEnum):
    A_STAR_ALGORITHM = "a_star"
    BFS_ALGORITHM = "bfs"
    #RECURSIVE_BACKTRACKER_ALGORITHM = "recursive_backtracker"


class AppMandatoryKeys(StrEnum):
    WIDTH = "WIDTH"
    HEIGHT = "HEIGHT"
    ENTRY = "ENTRY"
    EXIT = "EXIT"
    OUTPUT_FILE = "OUTPUT_FILE"
    PERFECT = "PERFECT"


class AppOptionalKeys(StrEnum):
    SEED = "SEED"
    THEME = "THEME"
    RENDERER = "RENDERER"
    ALGORITHM_GEN = "ALGORITHM_GEN"
    ALGORITHM_SOLV = "ALGORITHM_SOLV"


MANDATORY_KEYS: Final[tuple[str, ...]] = (
    tuple(key.value for key in AppMandatoryKeys)
)
OPTIONAL_KEYS: Final[tuple[str, ...]] = (
    tuple(key.value for key in AppOptionalKeys)
)
KNOWN_KEYS: Final[frozenset[str]] = frozenset(
    MANDATORY_KEYS + OPTIONAL_KEYS
)
DEFAULT_ALGORITHM_GEN: Final[
    MazeAlgorithmGen
] = MazeAlgorithmGen.BFS_ALGORITHM
DEFAULT_ALGORITHM_SOLV: Final[
    MazeAlgorithmSolv
] = MazeAlgorithmSolv.A_STAR_ALGORITHM


class ConfigError(ValueError):
    """Config error con un mensaje comprensible. PONER ESTE METODO TAMBIEN EN MazeError, falta."""
    @override
    def __str__(self) -> str:
        if not self.args:
            return f"Config error desconocido: {self.__class__.__name__}"
        return f"Config error {self.__class__.__name__}: {self.args[0]}"


class AppConfigParser:
    def __init__(self, text_to_parse: str):
        self.text_to_parse: str = text_to_parse

    def _strip_comment(self, raw_line: str) -> str:
        """Elimina comentarios completos o al final de una línea."""
        line = raw_line.strip()
        if not line or line.startswith("#"):
            return ""
        return line.split("#", 1)[0].strip()

    def _parse_int(self, name: str, raw: str) -> int:
        """Convierte un valor en entero con un error claro."""
        try:
            return int(raw)
        except ValueError as error:
            raise ConfigError(
                f"{name} debe ser un número entero "
                f"(valor recibido: '{raw}')."
            ) from error

    def _parse_positive_int(self, name: str, raw: str) -> int:
        """Convierte un valor en un entero mayor que cero."""
        value = self._parse_int(name, raw)
        if value <= 0:
            raise ConfigError(
                f"{name} debe ser mayor que cero "
                f"(valor recibido: {value})."
            )
        return value

    def _parse_bool(self, name: str, raw: str) -> bool:
        """Convierte ``true`` o ``false`` sin distinguir mayúsculas."""
        value = raw.strip().lower()
        if value == "true":
            return True
        if value == "false":
            return False
        raise ConfigError(
            f"{name} debe ser true o false "
            f"(valor recibido: '{raw}')."
        )

    def _parse_coordinates(self, name: str, raw: str) -> tuple[int, int]:
        """Convierte un valor ``x,y`` en una tupla de enteros."""
        parts = raw.split(",")
        if len(parts) != 2:
            raise ConfigError(
                f"{name} debe tener el formato x,y (valor recibido: '{raw}')."
            )
        try:
            x = int(parts[0].strip())
            y = int(parts[1].strip())
        except ValueError as error:
            raise ConfigError(
                f"{name} debe tener el formato x,y con números enteros "
                f"(valor recibido: '{raw}')."
            ) from error
        return x, y

    def _parse_choice(
        self, name: str, raw: str, allowed: tuple[str, ...]
    ) -> str:
        """Normaliza y valida un valor de una lista cerrada."""
        value = raw.strip().lower()
        if value not in allowed:
            options = ", ".join(allowed)
            raise ConfigError(
                f"{name} no válido: '{raw}'. Valores permitidos: {options}."
            )
        return value

    def _parse_config_values(self, text: str) -> dict[str, str]:
        """Extrae las claves y valores del contenido del fichero."""
        config_values: dict[str, str] = {}
        for number, raw_line in enumerate(text.splitlines(), start=1):
            line = self._strip_comment(raw_line)
            if not line:
                continue
            if line.count("=") == 0:
                raise ConfigError(
                    f"Error at line {number}: falta el carácter '=' "
                    "(el formato debe ser KEY=VALUE)."
                )
            if line.count("=") > 1:
                raise ConfigError(
                    f"Error at line {number}: There must be one '=' per line."
                )
            raw_key, raw_value = line.split("=", 1)
            key = raw_key.strip().upper()
            value = raw_value.strip()
            if not key:
                raise ConfigError(
                    f"Error at line {number}: The key can't be empty."
                )
            if key not in KNOWN_KEYS:
                raise ConfigError(
                    f"Error at line {number}: The given key is unknown."
                    f" Has incorrect format: '{key}'."
                )
            if key in config_values:
                raise ConfigError(
                    f"Error at line {number}: "
                    f"The given key is duplicated: '{key}'."
                )
            if not value:
                raise ConfigError(
                    f"Error at line {number}: "
                    f"The value of key '{key}' can't be empty."
                    "There must exist a value parameter."
                )
            config_values[key] = value
        return config_values

    def build_config(self) -> dict[str, Any]:
        """Construye la configuración tipada a partir de los valores."""
        config_values: dict[
            str, Any
        ] = self._parse_config_values(self.text_to_parse)
        missing = [
            key for key in MANDATORY_KEYS if key not in config_values
        ]
        if missing:
            raise ConfigError(
                f"Faltan claves obligatorias: {", ".join(missing)}."
            )
        width = self._parse_positive_int("WIDTH", config_values["WIDTH"])
        height = self._parse_positive_int("HEIGHT", config_values["HEIGHT"])
        entry = self._parse_coordinates("ENTRY", config_values["ENTRY"])
        exit_position = self._parse_coordinates("EXIT", config_values["EXIT"])
        for name, position in (("ENTRY", entry), ("EXIT", exit_position)):
            x, y = position
            if not (0 <= x < width and 0 <= y < height):
                raise ConfigError(
                    f"{name} ({x},{y}) está fuera del laberinto "
                    f"de {width}x{height}."
                )
        if entry == exit_position:
            raise ConfigError("ENTRY y EXIT deben ocupar celdas distintas.")
        perfect = self._parse_bool("PERFECT", config_values["PERFECT"])
        maze_seed = self._parse_int(
            "SEED", config_values["SEED"]
            if "SEED" in config_values else 42
        )
        algorithm_gen = self._parse_choice(
            "ALGORITHM_GEN",
            config_values.get("ALGORITHM_GEN", DEFAULT_ALGORITHM_GEN),
            tuple(item.value for item in MazeAlgorithmGen),
        )
        algorithm_solv = self._parse_choice(
            "ALGORITHM_SOLV",
            config_values.get("ALGORITHM_SOLV", DEFAULT_ALGORITHM_SOLV),
            tuple(item.value for item in MazeAlgorithmSolv)
        )
        theme = self._parse_choice(
            "THEME",
            config_values.get("THEME", DEFAULT_MAZE_THEME),
            MAZE_THEMES.keys(),
        )
        renderer = self._parse_choice(
            "RENDERER",
            config_values.get("RENDERER", DEFAULT_MAZE_RENDERER),
            MAZE_RENDERERS,
        )
        config_data = {
            "maze_width": width, "maze_height": height,
            "maze_entry": entry, "maze_exit": exit_position,
            "output_file": config_values["OUTPUT_FILE"],
            "perfect": perfect, "maze_algorithm_gen": algorithm_gen,
            "maze_seed": maze_seed, "maze_algorithm_solv": algorithm_solv,
            "maze_theme": theme, "app_renderer": renderer,
        }
        return config_data


class MazeConfig(BaseModel):
    maze_width: int
    maze_height: int
    maze_entry: tuple[int, int]
    maze_exit: tuple[int, int]
    perfect: bool
    output_file: str
    maze_seed: int
    maze_algorithm_gen: MazeAlgorithmGen
    maze_algorithm_solv: MazeAlgorithmSolv


class RendererConfig(BaseModel):
    maze_theme: MazeThemeEnum
    app_renderer: MazeRendererEnum


class AppConfig(BaseModel):
    """
    Config class for maze generation and rendering.
    This class uses Pydantic for data validation and type checking.
    Attributes:
        maze_width (int): Width of the maze.
        maze_height (int): Height of the maze.
        maze_entry (tuple[int, int]):
            Coordinates of the maze entry point (x, y).
        maze_exit (tuple[int, int]):
            Coordinates of the maze exit point (x, y).
        output_file (str): Output filename for the maze.
        perfect (bool): Indicates if the maze is perfect (no loops).
        maze_seed (int]): Seed for maze gneration.
        maze_algorithm_solv (MazeAlgorihmSolv]):
            Algorithm used for maze solving.
        maze_algorithm_gen (MazeAlgorthmGen]):
            Algorithm used for maze generation.
        maze_theme (MazeThemeEnum]): Theme used for maze endering.
        app_renderer (MazeRendeerEnum]):
            Renderer used for maze rendering.
    Raises:
        ValueError: If the maze entry or exit points
            are out of bounds or if they are the same.
        ValueError: If the maze width or height are not positive integers.
        ValueError: If the maze seed is not an integer.
        ValueError: If the maze algorithm is not a valid algorithm.
        ValueError: If the maze theme is not a valid theme name.
        ValueError: If the maze renderer is not a valid renderer type.
    """
    model_config = ConfigDict(
        extra="forbid",
        validate_assignment=True,
        validate_default=True,
        str_strip_whitespace=True,
    )
    maze_width: int = Field(gt=0, description="Width of the maze")
    maze_height: int = Field(gt=0, description="Height of the maze")
    maze_entry: tuple[int, int] = Field(
        description="Coordinates of the maze entry point(x,y)"
    )
    maze_exit: tuple[int, int] = Field(
        description="Coordinates of the maze exit point(x,y)"
    )
    output_file: str = Field(
        min_length=1, description="Output filename for the maze"
    )
    perfect: bool = Field(
        default=False, description="Indicates if the maze is perfect"
    )
    maze_seed: int = Field(
        default=42, description="Seed for maze generation."
    )
    maze_algorithm_gen: MazeAlgorithmGen = Field(
        default=DEFAULT_ALGORITHM_GEN,
        description="Algorithm used for maze generation."
    )
    maze_algorithm_solv: MazeAlgorithmSolv = Field(
        default=DEFAULT_ALGORITHM_SOLV,
        description="Algorithm used for maze solving."
    )
    maze_theme: MazeThemeEnum = Field(
        default=DEFAULT_MAZE_THEME,
        description="Theme used for maze rendering."
    )
    app_renderer: MazeRendererEnum = Field(
        default=DEFAULT_MAZE_RENDERER,
        description="Renderer used for maze rendering."
    )

    @model_validator(mode="after")
    def validate_coordinates(self):
        x, y = self.maze_entry
        if not (0 <= x < self.maze_width and 0 <= y < self.maze_height):
            raise ValueError(
                "Invalid configuration: Maze entry is out of bounds."
            )
        x, y = self.maze_exit
        if not (0 <= x < self.maze_width and 0 <= y < self.maze_height):
            raise ValueError(
                "Invalid configuration: Maze exit is out of bounds."
            )
        if self.maze_entry == self.maze_exit:
            raise ValueError(
                "Invalid configuration: Maze exit can't be the same as entry."
            )
        # Comprobar que tampoco pertenecen a las celdas del patron 42(seed-logo)
        return self

    @classmethod
    def from_file(cls, path: str | Path) -> AppConfig:
        """Carga y valida un fichero de configuración.
        Function that reads valid configuration and
        return a dictionary of configuration config_values for pydantic model.

        Args:
            path: Ruta del fichero ``KEY=VALUE``.
        Returns:
            La configuración ya validada.
        Raises:
            ConfigError: Si el fichero no existe, no se puede leer o
                contiene algún valor inválido.
        Usage:
            maze_config = AppConfig.from_file("config.txt")
        """
        config_path = Path(path)
        try:
            text = config_path.read_text(encoding="utf-8-sig")
        except FileNotFoundError as error:
            raise ConfigError(
                f"No se encontró el fichero de configuración: {config_path}"
            ) from error
        except UnicodeError as error:
            raise ConfigError(
                f"El fichero de configuración no está en UTF-8: {config_path}"
            ) from error
        except OSError as error:
            raise ConfigError(
                "No se pudo leer el fichero de configuración "
                f"{config_path}: {error}"
            ) from error
        except Exception as error:
            raise ConfigError(
                "Error desconocido al leer el fichero de configuración "
                f"{config_path}: {error}"
            ) from error
        try:
            return cls(**AppConfigParser(text).build_config())
        except Exception as error:
            raise ConfigError(
                f"Error en el fichero de configuración {config_path}: {error}"
            ) from error

    def get_maze_config(self) -> MazeConfig:
        return MazeConfig(
            **self.model_dump(include=set(MazeConfig.model_fields))
        )

    def get_renderer_config(self) -> RendererConfig:
        return RendererConfig(
            **self.model_dump(include=set(RendererConfig.model_fields))
        )
    """ USAGE (level: AppController)->
        maze_config = app_config.get_maze_config()
        renderer_config = app_config.get_renderer_config()

        maze_controller = MazeController(maze_config)
        app_renderer = AppRenderer(renderer_config)
    """
    def __str__(self):
        return (
            f"Maze Width: {self.maze_width}\n"
            f"Maze Height: {self.maze_height}\n"
            f"Maze Entry: {self.maze_entry}\n"
            f"Maze Exit: {self.maze_exit}\n"
            f"Perfect: {self.perfect}\n"
            f"Output File: {self.output_file}\n"
            f"Maze Seed: {self.maze_seed}\n"
            f"Maze Algorithm Gen: {self.maze_algorithm_gen}\n"
            f"Maze Algorithm Solv: {self.maze_algorithm_solv}\n"
            f"Maze Theme: {self.maze_theme}\n"
            f"App Renderer: {self.app_renderer}\n"
        )
