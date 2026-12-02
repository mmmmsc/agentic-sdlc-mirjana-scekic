"""Environment checks for COMMAND-INFRA-001.1 (local application deployment)."""

import importlib
import sys


def test_command_infra_001_1_s1_given_container_when_started_then_python_312():
    # GIVEN the test container built from the Dockerfile
    expected = (3, 12)

    # WHEN the Python interpreter version is read
    actual = sys.version_info[:2]

    # THEN the runtime is Python 3.12
    assert actual == expected


def test_command_infra_001_1_s1_given_source_when_imported_then_package_loads():
    # GIVEN the application source files are available in src/
    package_name = "mars_rover"

    # WHEN the application package is imported
    package = importlib.import_module(package_name)

    # THEN the package loads without third-party runtime packages
    assert package.__name__ == package_name
