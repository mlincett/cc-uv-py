## cookiecutter template for a uv-managed python project
A simple (for now) cookiecutter template for a python project managed with uv.

Feature summary:
- the project layout is based a merge of `uv init --package` and `uv init --lib`;
- the package provides a `__version__` attribute (retrieved via `importlib.metadata`);
- the package includes a `cli` module, meant to be invoked with `uv run project_slug`.