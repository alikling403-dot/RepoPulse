"""Filesystem checks used by RepoPulse."""
from pathlib import Path


def inspect_project(path: str | Path) -> list[dict[str, str | bool]]:
    """Return checks for common open-source repository files and folders."""
    root = Path(path).expanduser().resolve()
    checks = [
        ("README", any((root / name).is_file() for name in ("README", "README.md", "README.rst", "README.txt")), True),
        ("LICENSE", any((root / name).is_file() for name in ("LICENSE", "LICENSE.md", "LICENSE.txt")), True),
        (".gitignore", (root / ".gitignore").is_file(), False),
        ("Project metadata", any((root / name).is_file() for name in ("pyproject.toml", "setup.py", "package.json", "Cargo.toml", "go.mod")), False),
        ("Tests", any((root / name).is_dir() for name in ("tests", "test")), False),
        ("GitHub Actions", (root / ".github" / "workflows").is_dir(), False),
    ]
    return [
        {"name": name, "passed": passed, "required": required,
         "message": "found" if passed else ("missing (recommended)" if not required else "missing (required)")}
        for name, passed, required in checks
    ]
