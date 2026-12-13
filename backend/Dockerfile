# The API as a container, for any host that runs Docker images.
FROM python:3.12-slim
WORKDIR /app
COPY pyproject.toml ./
COPY src ./src
COPY sql ./sql
COPY seed ./seed
RUN pip install --no-cache-dir ".[api]"
ENV PORT=8000
# DATABASE_URL comes from the host's secret settings, never from this file.
CMD ["sh", "-c", "uvicorn sft.api.app:app --host 0.0.0.0 --port ${PORT}"]
