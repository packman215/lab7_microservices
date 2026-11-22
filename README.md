# Lab 6 — Containerization and CI

Проект состоит из двух FastAPI-микросервисов: API Gateway (8000) и Storage (8001), а также PostgreSQL 16.

## Запуск Docker Compose

1. Скопируйте шаблон переменных окружения: `cp .env.example .env`.
2. При необходимости измените `POSTGRES_PASSWORD` в `.env`.
3. Соберите и запустите сервисы: `docker compose up --build -d`.
4. Проверьте состояние: `docker compose ps`. Ожидайте `healthy` у `db`, `storage` и `api-gateway`.
5. Swagger: http://localhost:8000/docs и http://localhost:8001/docs.
6. Health: `curl http://localhost:8000/health` и `curl http://localhost:8001/health`.

Остановка: `docker compose down`. Данные PostgreSQL сохраняются в volume `postgres_data`. Для удаления данных используйте `docker compose down -v`.

## Локальная установка и тесты

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r storage/requirements.txt -r api-gateway/requirements.txt -r requirements-dev.txt
(cd storage && ../.venv/bin/python -m pytest -v tests)
(cd api-gateway && ../.venv/bin/python -m pytest -v tests)
.venv/bin/ruff check .
(cd storage && ../.venv/bin/mypy app)
(cd api-gateway && ../.venv/bin/mypy app)
```

## CI

GitHub Actions workflow `.github/workflows/ci.yml` запускается при `push` и `pull_request`: устанавливает зависимости в чистое virtualenv, запускает Ruff, Mypy и Pytest для обоих сервисов, затем собирает оба Docker-образа.

## Конфигурация

Настройки передаются через переменные окружения. Корневой `.env` содержит параметры PostgreSQL; реальные `.env` исключены из Git и Docker build context. В Compose Storage подключается к БД по hostname `db`, Gateway обращается к Storage по hostname `storage`.
