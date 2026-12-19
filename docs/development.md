# Development

How to set up the repository, check changes and release them.

## Setup

The project is managed with [uv](https://docs.astral.sh/uv/). The Python version is pinned in `.python-version` and every development dependency in `uv.lock`. One command installs both, plus the package itself in editable mode:

```
uv sync
```

## Layout

- `src/oxox/`: the library. `__init__.py` exports the [API](api.md); the submodules are internal.
- `tests/`: the pytest suite. Expected values come from the [rules](game-rules.md) and the [game model](game-model.md).

## Tests

```
uv run pytest
```

## Lint and format

[Ruff](https://docs.astral.sh/ruff/) does both. Its configuration lives in `pyproject.toml`.

```
uv run ruff check          # lint
uv run ruff format         # format in place
```

## CI

GitHub Actions runs the tests on Linux and macOS, plus lint and a format check, for every pull request and every push to `main`. It installs with `uv sync --locked`, so it fails when `uv.lock` is out of date with `pyproject.toml`; `uv lock` fixes that.

## Releases

The library is published on PyPI as [`oxox-lib`](https://pypi.org/project/oxox-lib/) and imported as `oxox`. Releases follow [SemVer](https://semver.org) for the [API](api.md):

- **Major:** a breaking change to the API, or a rule change that alters a result for some position.
- **Minor:** a compatible addition to the API.
- **Patch:** a bug fix, where the code disagreed with the rules.

A release is made only when the package changes; changes to docs or tooling alone aren't releases.

A release is the merge commit on `main` that raises the version in `pyproject.toml`, tagged with that version as `vMAJOR.MINOR.PATCH`. To release, merge a pull request that raises the version, then tag its merge commit and push the tag:

```
git tag -a v1.0.1 <merge-commit> -m "v1.0.1"
git push origin v1.0.1
```

The tag starts the Release workflow (`.github/workflows/release.yml`). It checks that the tagged commit is on `main` and that the tag matches the version in `pyproject.toml`, runs the tests and lint again, builds the wheel and the sdist with `uv build`, smoke-tests the wheel and uploads both to PyPI. PyPI accepts the upload through [trusted publishing](https://docs.pypi.org/trusted-publishers/): it trusts this repository's `release.yml` workflow running in the `pypi` environment, so no API token is stored anywhere. A version uploaded to PyPI can never be replaced, only yanked.
