FROM python:3.10-slim

WORKDIR /app
COPY pyproject.toml .
COPY src/ ./src/
RUN pip install --no-cache-dir .

VOLUME ["/app/data/input", "/app/data/qr-codes"]
CMD ["python", "-m", "qr_generator"]
