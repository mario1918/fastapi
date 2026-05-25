# FastAPI Example Project

A minimal FastAPI application with a root endpoint and a simple addition endpoint. This project includes a simple test suite to verify API behavior using `pytest`.

## Features

- FastAPI application with two endpoints
- Run locally with Uvicorn
- Simple request tests using `TestClient`

## Requirements

- Python 3.8+
- `fastapi`
- `uvicorn`
- `pytest`
- `pytest-cov`
- `httpx`

## Installation

1. Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Install project dependencies:

```bash
pip install -r requirements.txt
```

## Running the application

Start the FastAPI server with:

```bash
python main.py
```

The API will be available at `http://0.0.0.0:8000`.

## API Endpoints

### GET /

Returns a greeting message.

Example response:

```json
{
  "message": "Hello Mario. This is the root endpoint dict message"
}
```

### GET /add/{num1}/{num2}

Add two integers and return the sum.

Example request:

```bash
curl http://0.0.0.0:8000/add/2/3
```

Example response:

```json
{
  "total": 5
}
```

## Running tests

Run the test suite with:

```bash
pytest
```

## Project structure

- `main.py` - FastAPI application entrypoint
- `requirements.txt` - Python dependencies
- `tests/test_main.py` - API tests

## Notes

This repository is intended as a small demonstration of FastAPI and basic endpoint testing.