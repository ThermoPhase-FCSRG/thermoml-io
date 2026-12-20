"""Check the installed distribution against the release metadata."""

import tomllib
from importlib.metadata import distribution
from pathlib import Path

import yaml

import thermoml_io

ROOT = Path(__file__).resolve().parents[1]


def test_release_version_matches_installed_package() -> None:
    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
    pixi = tomllib.loads((ROOT / "pixi.toml").read_text(encoding="utf-8"))
    citation = yaml.safe_load((ROOT / "CITATION.cff").read_text(encoding="utf-8"))
    assert thermoml_io.__version__ == distribution("thermoml-io").version == project["version"]
    assert project["version"] == pixi["workspace"]["version"] == citation["version"]


def test_python_support_in_installed_metadata() -> None:
    package = distribution("thermoml-io")
    assert package.metadata["Requires-Python"] == ">=3.11"
    classifiers = package.metadata.get_all("Classifier")
    for minor in range(11, 16):
        assert f"Programming Language :: Python :: 3.{minor}" in classifiers
    assert "Tag: py3-none-any" in package.read_text("WHEEL").splitlines()
