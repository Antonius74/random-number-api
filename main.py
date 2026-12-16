from fastapi import FastAPI, Query
from fastapi.responses import PlainTextResponse
import random

app = FastAPI(title="Random Number API", description="Restituisce un numero casuale.", version="1.0.0")


@app.get("/", response_class=PlainTextResponse)
def random_number(
    minimo: int = Query(1, description="Valore minimo incluso"),
    massimo: int = Query(100, description="Valore massimo incluso"),
) -> str:
    if minimo > massimo:
        from fastapi import HTTPException

        raise HTTPException(status_code=400, detail="minimo deve essere minore o uguale a massimo")
    return str(random.randint(minimo, massimo))


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
