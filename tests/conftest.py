import shutil
import subprocess
from collections.abc import Iterator
from pathlib import Path

import pytest
import slint_testing

PROJECT_DIR = Path(__file__).resolve().parent.parent


@pytest.fixture(scope="session")
def app_command() -> list[str]:
    """Installs the npm packages, and returns the command to launch the application."""
    npm, node = shutil.which("npm"), shutil.which("node")
    assert npm and node, "Install Node.js to run the tests"
    subprocess.run([npm, "install"], cwd=PROJECT_DIR, check=True)
    return [node, "--import", "slint-ui/register", str(PROJECT_DIR)]


@pytest.fixture
def window(app_command: list[str]) -> Iterator[slint_testing.Window]:
    """Launches the application for each test, and closes it afterwards."""
    with slint_testing.Application(app_command) as app:
        window = app.first_window
        assert window is not None
        yield window
