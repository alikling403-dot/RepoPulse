"""Command-line interface for RepoPulse."""
import argparse
from pathlib import Path
from .checks import inspect_project


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="repopulse",
        description="Check a project folder for common open-source repository essentials.",
    )
    parser.add_argument("path", nargs="?", default=".", help="Project directory to inspect (default: current directory)")
    parser.add_argument("--strict", action="store_true", help="Fail if any recommended check is missing")
    args = parser.parse_args(argv)

    root = Path(args.path).expanduser()
    if not root.exists() or not root.is_dir():
        parser.error(f"not a directory: {root}")

    checks = inspect_project(root)
    print(f"RepoPulse report: {root.resolve()}")
    print("-" * 58)
    for item in checks:
        mark = "PASS" if item["passed"] else "WARN"
        print(f"[{mark}] {item['name']}: {item['message']}")

    passed = sum(bool(item["passed"]) for item in checks)
    print("-" * 58)
    print(f"Summary: {passed}/{len(checks)} checks passed")
    failed_required = any(not item["passed"] and item["required"] for item in checks)
    failed_any = any(not item["passed"] for item in checks)
    return 1 if failed_required or (args.strict and failed_any) else 0
