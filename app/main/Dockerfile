FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py /app/app.py

EXPOSE 8000
ENV SERVICE_A_URL=http://service-a:8001
ENV SERVICE_B_URL=http://service-b:8002
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]


