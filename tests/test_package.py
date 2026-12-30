"""Install Core independently of every runtime and simulator."""

import subprocess
import sys
from pathlib import Path

from hamcrest import assert_that, equal_to


def test_the_installed_package_imports_outside_the_checkout(
    tmp_path: Path,
) -> None:
    result = subprocess.run(
        [
            sys.executable,
            "-I",
            "-c",
            """
from importlib import import_module
from pkgutil import walk_packages
import robocell_core
for module in walk_packages(robocell_core.__path__, "robocell_core."):
    import_module(module.name)
""",
        ],
        cwd=tmp_path,
        check=False,
        capture_output=True,
        text=True,
        timeout=10,
    )
    assert_that(
        result.returncode, equal_to(0), f"Imports failed with {result.stderr}"
    )
