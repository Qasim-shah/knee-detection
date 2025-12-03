# Contributing Guide

## Development Environment
1. Create virtual env: `python3 -m venv .venv && source .venv/bin/activate`
2. Install dependencies + test extras: `pip install -r requirements.txt && pip install .[tests]`
3. Ensure `PYTHONPATH=src` when running modules or pytest locally

## Coding Standards
- Use type hints for new functions and prefer explicit return types
- Follow existing logging pattern via `log_event` for pipeline steps
- Keep functions pure when practical; avoid mutating global state
- Add concise docstrings for public functions detailing inputs/outputs
- Limit comment usage to non-obvious logic; match repository style (lower_snake_case)

## Testing
- Add or update pytest coverage for each new module, loader, or feature
- Place dataset fixtures under `tests/fixtures/`; use parametrization for multiple datasets
- Run `pytest --cov=bkl` before submitting a PR
- For heavy data scenarios, craft small representative samples instead of committing raw assets

## Documentation
- Update `README.md` and relevant docs (`docs/`) when schema, configs, or workflows change
- Include architecture diagrams or tables for complex features
- Document new CLI flags and configuration options

## Pull Requests
- Summarize key changes and link datasets/issues
- Ensure formatting passes (use `black`/`isort` if added to toolchain)
- Keep commits focused; avoid bundling unrelated refactors with feature work

## Release Management
- Bump version in `pyproject.toml` when breaking schema, CLI flags, or output structure changes
- Update changelog (if present) and communicate ingestion impacts to ops/data teams
