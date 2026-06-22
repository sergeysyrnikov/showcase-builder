import tomllib
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

try:
    __version__ = version("showcase_builder")
except PackageNotFoundError:
    _pyproject = Path(__file__).resolve().parent.parent / "pyproject.toml"
    __version__ = tomllib.loads(_pyproject.read_text(encoding="utf-8"))["project"]["version"]
