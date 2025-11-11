from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime, timezone
import socket

app = FastAPI(title="Service A")


class ServiceAInfo(BaseModel):
	 service: str
	 timestamp_utc: str
	 host: str


@app.get("/info", response_model=ServiceAInfo)
def get_info() -> ServiceAInfo:
	 now = datetime.now(timezone.utc).isoformat()
	 hostname = socket.gethostname()
	 return ServiceAInfo(service="A", timestamp_utc=now, host=hostname)


