# AGENTS.md

Python SDK for the Phoneflow API, published to PyPI as `phoneflow`.

## Structure

- `src/phoneflow/_client/`: generated from the OpenAPI spec by `openapi-python-client`. Never edit manually.
- `src/phoneflow/__init__.py`: hand-written entry point (`Phoneflow` and `AsyncPhoneflow` clients).
- `src/phoneflow/models.py`: re-exports the generated models.
- `templates/api_init.py.jinja`: overrides the generator template for `_client/api/__init__.py` to generate the `PhoneflowClient` and `AsyncPhoneflowClient` classes, with one method per operation, request body fields as keyword arguments, and `PhoneflowError` raised on error responses.
- `openapi-python-client.yaml`: generator config.

## Releasing a new version

1. Regenerate if the API changed: `scripts/generate.sh`, then review the diff in `src/phoneflow/_client/`.

2. Add an entry at the top of `CHANGELOG.md` with the new version as heading, e.g. `## 0.2.0`.

3. Run `scripts/release.sh` and pick the number of the version that matches the changelog heading. While on `0.x`, use minor for new features or breaking changes and patch for fixes.

   The script updates `pyproject.toml` and `uv.lock`, commits every change as `chore: release vX.Y.Z`, creates the `vX.Y.Z` tag and pushes both. It stops if the version has no `CHANGELOG.md` entry.

4. The tag triggers `.github/workflows/publish.yml`, which checks that the tag matches `pyproject.toml`, builds and publishes to PyPI through Trusted Publishing with provenance.
