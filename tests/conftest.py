"""Import metagene helpers without loading research data."""
import importlib
from pathlib import Path

import pytest


@pytest.fixture
def helpers(monkeypatch):
    path = Path(__file__).resolve().parents[1] / '07_metagene'
    monkeypatch.syspath_prepend(str(path))
    return {name: importlib.import_module(name) for name in ['misc', 'normalization_functions', 'density']}
