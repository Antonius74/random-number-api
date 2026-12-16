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

## MCP server for LLM clients

The service also exposes a Model Context Protocol (MCP) Streamable HTTP endpoint at `/mcp`. It provides the `get_random_number` tool, which returns an integer from 1 to 64, inclusive.

For a local server, configure an MCP-compatible client to connect to:

```text
http://localhost:8000/mcp
```

After deploying the service, use `https://random-number-api.onrender.com/mcp` as the MCP endpoint. The service accepts MCP connections at that Render hostname and on localhost for development.

## Number and orientation service

A second, independent service draws a number between 1 and 64 (inclusive), applies `(number % 22) + 1`, then returns the result followed by a random orientation. `0` maps to `dritto` and `1` maps to `capovolto`. The printed number is therefore between 1 and 22. Example output:

```text
12 dritto
```

Run it locally with:

```bash
uvicorn oriented_service:app --reload
```

Its HTTP endpoint is `http://localhost:8000/`, and its MCP Streamable HTTP endpoint is `http://localhost:8000/mcp`. Render is configured to deploy it as a separate `random-number-orientation` service, with the MCP endpoint at `https://random-number-orientation.onrender.com/mcp` after deployment.

## Deploy on Render

This repository includes a `render.yaml` blueprint. In Render, create a new Blueprint deployment and connect this repository. Render will install the dependencies and start the API using the platform-provided port.

The free web service may spin down after inactivity and can take a short time to wake up on the next request.
