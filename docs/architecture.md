# Architecture

## Service topology

```mermaid
flowchart LR
    Client -->|HTTP JSON| Gateway[api-gateway :8000]
    Gateway -->|REST via httpx| Storage[storage :8001]
    Storage --> Repo[(In-memory repository)]
```

## Responsibilities and boundaries

- **api-gateway** is the public entry point. It validates input with Pydantic, creates identifiers, orchestrates the use case and translates downstream failures into HTTP 503 responses.
- **storage** owns item data and its repository. Gateway never imports the storage package or accesses its dictionary; it uses only the HTTP contract.
- Each service is independently started and has its own requirements and configuration. Host and port are read from `STORAGE_HOST` / `STORAGE_PORT` and `GATEWAY_HOST` / `GATEWAY_PORT` in the respective `.env` files.

## Layers and dependency direction

Within each service, the request path is `api -> domain -> storage`.
- `api`: FastAPI routers and request/response DTOs.
- `domain`: framework-independent models, rules, errors and Protocol ports.
- `storage`: concrete adapters. In storage service this is an in-memory repository; in gateway it is the HTTP client adapter implementing the domain port.
- `config.py`: outer configuration boundary; `main.py` is the composition root and wires concrete dependencies.

The domain does not import FastAPI, httpx, settings or repository implementations. Dependencies are injected through constructors. This follows the lecture's rule that dependencies point inward.

## Contracts and consistency

The internal REST contract uses JSON objects with `id`, `title` and `description`. Gateway creates an item identifier and sends the item to storage. The response is mapped back to the gateway's response DTO. Storage is the owner of the data; gateway does not share its in-memory storage.

The current synchronous HTTP flow is strongly coupled in time: if storage is unavailable, gateway cannot complete the operation. The HTTP adapter has an explicit timeout, logs are written to stdout, and gateway responds with HTTP 503. The assignment explicitly permits an in-memory dictionary, so this implementation is a teaching/demo version; storage data is lost when its process stops.

## Configuration

`pydantic-settings` reads prefixed environment variables and `.env` files. Host, port, storage base URL, timeout and log level are configurable. Each `main.py` passes the configured host, port and log level to `uvicorn.run`; the documented launch command is `python -m app.main`, without hard-coded host/port CLI arguments. `.env` is ignored by git. Invalid timeout/port values fail validation at startup.
