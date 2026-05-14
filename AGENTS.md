# Purpose

This repository is a Python API test project for validating example endpoints on the public DummyJSON API with pytest. The existing tests cover `POST /auth/login` and `GET /products/1`.

# Repository structure

- `tests/api/`: pytest API test files.
- `tests/api/test_post_auth_login_happy_path.py`: login API test for `POST /auth/login`.
- `tests/api/test_get_product_by_id.py`: product API test for `GET /products/1`.
- `src/clients/http_client.py`: shared `requests.Session` wrapper that applies the configured base URL, JSON content type header, and a 10 second timeout for `get()` and `post()`.
- `src/clients/auth_client.py`: auth API client with `AuthClient.login()`.
- `src/clients/product_client.py`: product API client with `ProductClient.get_product_by_id()`.
- `config/settings.py`: loads `.env` with `python-dotenv` and exposes `settings.base_url`.
- `pytest.ini`: configures pytest to discover tests under `tests` and sets `pythonpath = .`.
- `requirements.txt`: Python test dependencies.
- `README.md`: setup instructions, supported pytest commands, base URL override, and test-writing workflow.
- `.gitignore`: excludes Python caches, virtual environments, pytest/cache artifacts, coverage output, and local `.env` files.
- `hello_world.txt`: tracked root text file containing `Hello World`.

# Test stack

- Tests are written in Python.
- The test framework is `pytest`.
- HTTP/API automation uses `requests`.
- Environment loading uses `python-dotenv`.
- Existing tests import client classes from `src/clients/` and use plain `assert` statements for response validation.
- Existing tests print response JSON using the standard library `pprint` and are documented to run with `pytest -s` when output should be shown.

# Test organization and naming conventions

- API tests live in `tests/api/`.
- Test files follow pytest discovery naming with `test_*.py`.
- Existing test file names include the HTTP method, API area, endpoint/action, and scenario, such as `test_post_auth_login_happy_path.py` and `test_get_product_by_id.py`.
- Test functions are module-level functions named `test_*`, such as `test_post_auth_login_happy_path()` and `test_get_product_by_id_smoke()`.
- Tests instantiate the relevant API client inside the test function.
- Tests assert `response.status_code` before asserting response body fields.
- Existing tests parse the response with `response.json()` after the status assertion.
- Shared request behavior lives in `src/clients/http_client.py`.
- Endpoint-specific reusable methods live in client classes under `src/clients/`.
- No pytest fixtures, `conftest.py`, factories, mocks, snapshots, page objects, reporters, or shared setup/teardown files are present.
- No CI workflow files are present, including no `.github/` workflows.

# How to run tests

Run all tests:

```bash
pytest -s
```

Run only product tests:

```bash
pytest -k "product"
```

Run with more detail:

```bash
pytest -v --tb=short
```

Run exact test files:

```bash
pytest tests/api/test_get_product_by_id.py
pytest tests/api/test_post_auth_login_happy_path.py
```

The README also documents:

```bash
pytest
```

# Configuration and environments

- Runtime configuration lives in `config/settings.py`.
- `config/settings.py` calls `load_dotenv()` and exposes `settings.base_url`.
- `BASE_URL` overrides the default base URL.
- The default base URL is `https://dummyjson.com`.
- Local `.env` and `.env.*` files are ignored by `.gitignore`.
- `pytest.ini` sets `testpaths = tests` and `pythonpath = .`.
- Documented setup requires Python 3.11 or newer, a virtual environment, and dependencies from `requirements.txt`.
- Documented dependency installation commands are:

```bash
pip install -r requirements.txt
pip3 install -r requirements.txt
```

- Documented virtual environment commands include:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
```

- Documented base URL override:

```bash
export BASE_URL="https://dummyjson.com"
```

# HTTP/API client usage

- A dedicated shared HTTP client exists at `src/clients/http_client.py`.
- `HttpClient` reads `settings.base_url`, strips a trailing slash, creates a `requests.Session`, and sets `Content-Type: application/json`.
- `HttpClient.get()` and `HttpClient.post()` prepend the configured base URL to the provided path and pass `timeout=10`.
- Endpoint clients wrap `HttpClient` instead of calling `requests` directly from tests.
- `AuthClient.login()` posts to `/auth/login` with `username`, `password`, and `expiresInMins`.
- `ProductClient.get_product_by_id()` gets `/products/{product_id}`.
- Existing tests assert against the raw `requests.Response` returned by client methods.

# Required implementation patterns

- Add API tests under `tests/api/`.
- Add or update endpoint methods in `src/clients/` before writing tests that need those API calls.
- Use existing client classes from `src/clients/` in tests.
- Keep shared request behavior in `src/clients/http_client.py`.
- Read the API base URL through `config.settings.settings`; do not duplicate the base URL in client methods.
- Assert the HTTP status code before asserting useful response data.
- Use pytest module-level `test_*` functions and plain `assert` statements.
- Use relative API paths in client methods, such as `/auth/login` or `/products/{product_id}`.

# Anti-patterns to avoid

- Do not put API tests outside `tests/api/`.
- Do not call `requests` directly from test files when an endpoint client method should own the API call.
- Do not hardcode the DummyJSON base URL inside request logic or endpoint client methods.
- Do not bypass `HttpClient` for shared headers, base URL handling, or request timeout behavior.
- Do not add claims about fixtures, mocks, reporters, browser automation, mobile automation, CI workflows, or coverage unless those files are added to the repository.
