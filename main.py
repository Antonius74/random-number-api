from contextlib import asynccontextmanager
import random

from fastapi import FastAPI, Query
from fastapi.responses import PlainTextResponse
from mcp.server.mcpserver import MCPServer
from mcp.server.transport_security import TransportSecuritySettings

RENDER_HOST = "random-number-api.onrender.com"

mcp_server = MCPServer("Random Number API")


@mcp_server.tool()
def get_random_number() -> int:
    """Return a random integer from 1 to 64, inclusive."""
    return random.randint(1, 64)


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with mcp_server.session_manager.run():
        yield


mcp_app = mcp_server.streamable_http_app(
    json_response=True,
    stateless_http=True,
    transport_security=TransportSecuritySettings(
        allowed_hosts=[
            RENDER_HOST,
            f"{RENDER_HOST}:*",
            "localhost:*",
            "127.0.0.1:*",
        ]
    ),
    host="0.0.0.0",
)


app = FastAPI(
    title="Random Number API",
    description="REST and MCP service that returns random numbers.",
    version="1.0.0",
    lifespan=lifespan,
)


@app.get("/", response_class=PlainTextResponse)
def random_number(
    minimo: int = Query(1, description="Valore minimo incluso"),
    massimo: int = Query(64, description="Valore massimo incluso"),
) -> str:
    if minimo > massimo:
        from fastapi import HTTPException

        raise HTTPException(status_code=400, detail="minimo deve essere minore o uguale a massimo")
    return str(random.randint(minimo, massimo))


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


# Mount last so FastAPI's REST endpoints and documentation keep precedence.
app.mount("/", mcp_app)
