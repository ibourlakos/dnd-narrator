FROM python:3.12-slim

WORKDIR /app

COPY pyproject.toml ./
COPY dnd_narrator ./dnd_narrator
RUN pip install --no-cache-dir .

CMD ["uvicorn", "dnd_narrator.main:app", "--host", "0.0.0.0", "--port", "8000"]
