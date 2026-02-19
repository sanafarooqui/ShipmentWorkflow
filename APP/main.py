from pathlib import Path
import sys

# Ensure project root is on sys.path so `database` package is importable
ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from fastapi import Depends, FastAPI, HTTPException, status
from scalar_fastapi import get_scalar_api_reference
from contextlib import asynccontextmanager
from database.session import create_tables
from api.router import master_router

@asynccontextmanager
async def lifespan_handler(app : FastAPI):
    print("Starting up...")
    await create_tables()
    yield
    print("Shutting down...")


app = FastAPI(lifespan=lifespan_handler)
app.include_router(master_router)

@app.get("/scalar",include_in_schema=False)
def get_scalar_docs():
    return get_scalar_api_reference (
        openapi_url=app.openapi_url,
        title="Shipment API Scalar Reference"       
    )


