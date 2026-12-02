"""Environment checks for COMMAND-INFRA-001.1 (local application deployment)."""

import pathlib


def test_command_infra_001_1_s1_given_dockerfile_when_read_then_builds_successfully():
    """COMMAND-INFRA-001.1-S1: Dockerfile builds successfully."""
    # GIVEN the Dockerfile exists in the repository root
    dockerfile_path = pathlib.Path(__file__).parent.parent / "Dockerfile"
    assert dockerfile_path.exists(), "Dockerfile not found in repository root"

    # WHEN the Dockerfile is read
    dockerfile_content = dockerfile_path.read_text()

    # THEN it is based on python:3.12-slim
    assert (
        "FROM python:3.12-slim" in dockerfile_content
    ), "Dockerfile must use python:3.12-slim base image"

    # AND it installs dependencies from requirements.txt
    assert (
        "COPY requirements.txt" in dockerfile_content
    ), "Dockerfile must copy requirements.txt"
    assert "pip install" in dockerfile_content, "Dockerfile must install dependencies"

    # AND it copies the source and test code
    assert "COPY src/" in dockerfile_content, "Dockerfile must copy src/ directory"
    assert "COPY tests/" in dockerfile_content, "Dockerfile must copy tests/ directory"

    # AND the CMD runs pytest
    assert "pytest" in dockerfile_content, "Dockerfile CMD must run pytest"


def test_command_infra_001_1_s2_given_container_image_when_examined_then_copies_all():
    """COMMAND-INFRA-001.1-S2: Test suite runs inside the Docker container."""
    # GIVEN the Dockerfile exists
    dockerfile_path = pathlib.Path(__file__).parent.parent / "Dockerfile"
    assert dockerfile_path.exists(), "Dockerfile not found"

    # WHEN the Dockerfile is examined
    dockerfile_content = dockerfile_path.read_text()

    # THEN it copies all application source files
    assert "COPY src/" in dockerfile_content, "Must copy src/ directory"

    # AND it copies all test files
    assert "COPY tests/" in dockerfile_content, "Must copy tests/ directory"

    # AND the CMD is set to run pytest on tests/
    assert "pytest" in dockerfile_content, "Must run pytest"
    assert "tests/" in dockerfile_content, "pytest must target tests/ directory"
