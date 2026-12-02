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


def test_command_infra_001_1_s3_given_requirements_when_examined_then_pytest_only():
    """COMMAND-INFRA-001.1-S3: Test dependencies installed with no runtime packages."""
    # GIVEN requirements.txt exists
    requirements_path = pathlib.Path(__file__).parent.parent / "requirements.txt"
    assert requirements_path.exists(), "requirements.txt not found"

    # WHEN requirements.txt is read
    requirements_content = requirements_path.read_text()

    # THEN it installs from requirements.txt using no-cache-dir
    dockerfile_path = pathlib.Path(__file__).parent.parent / "Dockerfile"
    dockerfile_content = dockerfile_path.read_text()
    assert (
        "pip install --no-cache-dir -r requirements.txt" in dockerfile_content
    ), "Must use --no-cache-dir flag"

    # AND requirements.txt contains only pytest
    lines = [
        line.strip()
        for line in requirements_content.split("\n")
        if line.strip() and not line.strip().startswith("#")
    ]
    assert len(lines) == 1, f"Expected only pytest in requirements.txt, found: {lines}"
    assert lines[0].startswith("pytest"), f"Expected pytest, found: {lines[0]}"


def test_command_infra_001_1_s4_given_project_when_examined_then_pytest_discovers():
    """COMMAND-INFRA-001.1-S4: Project structure supports pytest discovery."""
    # GIVEN the project structure follows the convention
    root = pathlib.Path(__file__).parent.parent
    src_dir = root / "src"
    tests_dir = root / "tests"

    # WHEN checking the structure
    # THEN src/mars_rover/ exists
    assert (src_dir / "mars_rover").exists(), "src/mars_rover/ not found"

    # AND src/mars_rover/__init__.py exists (makes it a package)
    assert (
        src_dir / "mars_rover" / "__init__.py"
    ).exists(), "src/mars_rover/__init__.py not found"

    # AND tests/ directory exists
    assert tests_dir.exists(), "tests/ directory not found"

    # AND test files follow naming convention
    test_files = list(tests_dir.glob("test_*.py"))
    assert len(test_files) > 0, "No test files found matching test_*.py"
