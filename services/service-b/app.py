from fastapi import FastAPI
from pydantic import BaseModel
import random
import socket

app = FastAPI(title="Service B")


class ServiceBInfo(BaseModel):
	 service: str
	 random_number: int
	 host: str


@app.get("/info", response_model=ServiceBInfo)
def get_info() -> ServiceBInfo:
	 hostname = socket.gethostname()
	 return ServiceBInfo(service="B", random_number=random.randint(1, 1000000), host=hostname)


