"""The one place that says which launcher sources the tests build and run.

KOMP_LAUNCHER_TREE names another public tree, for example the one of an older release.
"""
import os
from pathlib import Path

REPO = Path(os.environ.get('KOMP_LAUNCHER_TREE') or Path(__file__).resolve().parents[2] / '.work/main_public').resolve()
SRC = REPO / 'KrinikOblivionLauncher'
