# Cursor AI Agents Workshop Repo

A Python project for learning how to use AI coding agents in Cursor with an API and pytest.

This repo already includes:
- a shared HTTP client
- simple API client classes
- example API tests against a public demo API

<br/>

## What You Are Testing

This project uses [DummyJSON](https://dummyjson.com/docs), a public fake API.

Example endpoints in this repo:
- `POST /auth/login`
- `GET /products/1`

Demo login:
- Username: `emilys`
- Password: `emilyspass`

These working demo credentials come from DummyJSON user seed data:
- [`https://dummyjson.com/users`](https://dummyjson.com/users)

Login itself is performed with `POST /auth/login`.

<br/>

## Before You Start

Make sure you have:
- Python 3.11 or newer
- `pip` / `pip3`
- a terminal

Check your Python version:

```bash
python3 --version
```

If you see a version lower than `3.11`, update Python before creating the virtual environment.

Use the exact Python version you installed in the commands below.
Examples:
- macOS: `python3.11` or `python3.12`
- Windows: `py -3.11` or `py -3.12`

<br/>
<br/>

## Update Python

### macOS

If you use Homebrew:

```bash
brew install python@3.12
python3.12 --version
```

If you installed Python `3.11` instead, use `python3.11` in the commands below.

Then create the virtual environment with the same Python version you installed:

```bash
python3.12 -m venv .venv
```

<br/>

### Windows

Install Python 3.11+ from [python.org](https://www.python.org/downloads/windows/).

During install:
- enable `Add python.exe to PATH`

Then verify:

```powershell
py -3.12 --version
```

Create the virtual environment with:

```powershell
py -3.12 -m venv .venv
```

If you installed Python `3.11` instead, replace `3.12` with `3.11`.

<br/>
<br/>

## Setup

1. Create a virtual environment:

macOS:

```bash
python3.12 -m venv .venv
```

Windows PowerShell:

```powershell
py -3.12 -m venv .venv
```

If you installed Python `3.11` instead, replace `3.12` with `3.11`.

2. Activate it:

macOS or Linux:

```bash
source .venv/bin/activate
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

3. Install the dependencies:

```bash
pip install -r requirements.txt

# or

pip3 install -r requirements.txt
```

<br/>

## Run The Tests

Run all tests:

```bash
pytest -s
```

Run only product tests:

```bash
pytest -k "product"
```

Run with a bit more detail:

```bash
pytest -v --tb=short
```

Run exact tests:
```bash
pytest tests/api/test_get_product_by_id.py
pytest tests/api/test_post_auth_login_happy_path.py
```

<br/>
<br/>

## Project Layout

- `tests/api/` test files
- `src/clients/http_client.py` shared request logic
- `src/clients/auth_client.py` auth API client
- `src/clients/product_client.py` product API client
- `config/settings.py` base URL settings

<br/>

## Base URL

The default API base URL is already configured:

```bash
https://dummyjson.com
```

You usually do not need to change anything.

If you want to override it:

```bash
export BASE_URL="https://dummyjson.com"
```

<br/>

## How Tests Are Written

- Tests live in `tests/api/`
- Test files use client classes from `src/clients/`
- Tests should assert status code first
- Then they should assert useful response data

<br/>

## Typical Workflow

1. Add or update a client method in `src/clients/`
2. Write a test in `tests/api/`
3. Run `pytest`
