FROM python:3.10-slim

WORKDIR /app
COPY api /app/api
COPY reviewer /app/reviewer

RUN pip install -r api/requirements.txt

CMD ["uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "7860"]
