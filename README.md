# Random Number API

A small FastAPI service that returns a random integer.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

The service is available at `http://localhost:8000`. Interactive API documentation is available at `/docs`.

## Endpoints

### `GET /`

Returns a plain-text random integer from 1 to 64 by default (both endpoints included).

Optional query parameters set the inclusive range:

```text
GET /?minimo=10&massimo=20
```

If `minimo` is greater than `massimo`, the API returns HTTP 400.

### `GET /health`

Returns a JSON health status:

```json
{"status":"ok"}
```

## Deploy on Render

This repository includes a `render.yaml` blueprint. In Render, create a new Blueprint deployment and connect this repository. Render will install the dependencies and start the API using the platform-provided port.

The free web service may spin down after inactivity and can take a short time to wake up on the next request.
