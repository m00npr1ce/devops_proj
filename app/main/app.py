from fastapi import FastAPI
from pydantic import BaseModel
import httpx
import os

SERVICE_A_URL = os.getenv("SERVICE_A_URL", "http://service-a:8001")
SERVICE_B_URL = os.getenv("SERVICE_B_URL", "http://service-b:8002")

app = FastAPI(title="Aggregator App")


class AggregateResponse(BaseModel):
	 a: dict
	 b: dict


@app.get("/aggregate", response_model=AggregateResponse)
async def aggregate() -> AggregateResponse:
	 async with httpx.AsyncClient(timeout=5.0) as client:
		 a_resp = await client.get(f"{SERVICE_A_URL}/info")
		 b_resp = await client.get(f"{SERVICE_B_URL}/info")
		 a_resp.raise_for_status()
		 b_resp.raise_for_status()
		 return AggregateResponse(a=a_resp.json(), b=b_resp.json())


