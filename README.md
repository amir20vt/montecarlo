# montecarlo

![PyPI version](https://img.shields.io/pypi/v/montecarlo.svg)

Monte Carlo simulation tools for physics (Ising model, BitString, etc.)

* [GitHub](https://github.com/AmirW/montecarlo/) | [PyPI](https://pypi.org/project/montecarlo/) | [Documentation](https://AmirW.github.io/montecarlo/)
* Created by [Amir Winfield](https://audrey.feldroy.com/) | GitHub [@amir20](https://github.com/amir20) | PyPI [@amir20](https://pypi.org/user/amir20/)
* MIT License

## Features

* TODO

## Documentation

Documentation is built with [Zensical](https://zensical.org/) and deployed to GitHub Pages.

* **Live site:** https://AmirW.github.io/montecarlo/
* **Preview locally:** `just docs-serve` (serves at http://localhost:8000)
* **Build:** `just docs-build`

API documentation is auto-generated from docstrings using [mkdocstrings](https://mkdocstrings.github.io/).

Docs deploy automatically on push to `main` via GitHub Actions. To enable this, go to your repo's Settings > Pages and set the source to **GitHub Actions**.

## Development

To set up for local development:

```bash
# Clone your fork
git clone git@github.com:your_username/montecarlo.git
cd montecarlo

# Install in editable mode with live updates
uv tool install --editable .
```

This installs the CLI globally but with live updates - any changes you make to the source code are immediately available when you run `montecarlo`.

Run tests:

```bash
uv run pytest
```

Run quality checks (format, lint, type check, test):

```bash
just qa
```

## Author

montecarlo was created in 2026 by Amir Winfield.

Built with [Cookiecutter](https://github.com/cookiecutter/cookiecutter) and the [audreyfeldroy/cookiecutter-pypackage](https://github.com/audreyfeldroy/cookiecutter-pypackage) project template.
