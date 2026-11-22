FROM python:3.12-slim AS builder
WORKDIR /build
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

FROM python:3.12-slim
RUN adduser --disabled-password --gecos "" app
WORKDIR /app
COPY --from=builder /install /usr/local
COPY --chown=app:app app ./app
USER app
EXPOSE 8001
CMD ["python", "-m", "app.main"]
