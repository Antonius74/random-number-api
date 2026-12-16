from contextlib import asynccontextmanager
import random

from fastapi import FastAPI, Query
from fastapi.responses import PlainTextResponse
from mcp.server.mcpserver import MCPServer
from mcp.server.transport_security import TransportSecuritySettings

RENDER_HOST = "random-number-orientation.onrender.com"


def draw_number_and_orientation(minimo: int = 1, massimo: int = 64) -> str:
    number = (random.randint(minimo, massimo) % 22) + 1
    orientation = "capovolto" if random.randint(0, 1) == 1 else "dritto"
    return f"{number} {orientation}"


mcp_server = MCPServer("Random Number and Orientation")


@mcp_server.tool()
def get_random_number_and_orientation() -> str:
    """Return a random number from 1 to 64 and its orientation in Italian."""
    return draw_number_and_orientation()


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
    title="Random Number and Orientation API",
    description="Returns a random number from 1 to 64 with a random orientation.",
    version="1.0.0",
    lifespan=lifespan,
)


@app.get("/", response_class=PlainTextResponse)
def random_result(
    minimo: int = Query(1, description="Valore minimo incluso"),
    massimo: int = Query(64, description="Valore massimo incluso"),
) -> str:
    if minimo > massimo:
        from fastapi import HTTPException

        raise HTTPException(status_code=400, detail="minimo deve essere minore o uguale a massimo")
    return draw_number_and_orientation(minimo, massimo)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


app.mount("/", mcp_app)
