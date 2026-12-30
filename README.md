# RepoPulse

RepoPulse is a small, dependency-free Python command-line tool that checks a local project folder for common open-source repository essentials.

## What it checks

- README file
- LICENSE file
- `.gitignore`
- Basic project metadata (`pyproject.toml`, `setup.py`, or `package.json`)
- Test directory
- GitHub Actions workflow directory

It prints a simple report and returns a non-zero exit code when required files are missing.

## Requirements

- Python 3.9+

## Usage

```bash
python -m repopulse .
```

Check another folder:

```bash
python -m repopulse /path/to/project
```

Strict mode treats missing recommended files as failures:

```bash
python -m repopulse . --strict
```

## Development

Run the tests:

```bash
python -m unittest discover -s tests -v
```

## Scope

RepoPulse inspects the local filesystem only. It does not contact GitHub, upload files, or modify the scanned project.

## Contributing

Issues and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT. See [LICENSE](LICENSE).
