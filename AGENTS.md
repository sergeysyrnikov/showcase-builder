# Showcase Builder Service — AGENTS.md

Краткий контекст для AI-ассистентов при работе с репозиторием.

## Назначение

**Showcase Builder** — backend для конструктора витрин займов (MVP). Хранит настройки витрины и каталог офферов, отдаёт Public API для клиентского HTML (`app/templates/index.html`). NATS/RPC в проекте **нет**.

## Сущности

- **Showcase** (`app/domain/models/showcase.py`) — `slug`, дизайн (цвета, шрифты, тексты), баннеры, `tracking_domain`
- **Offer** (`app/domain/models/offer.py`) — `external_id`, условия займа, логотипы, USP, `url`

Таблицы: `showcases`, `offers`.

## Ключевые эндпойнты

| Маршрут | Файл |
|---------|------|
| `GET /api/v1/public/showcase/{slug}` | `app/interfaces/api/routes/public_showcase.py` |
| `GET /`, `GET /{slug}` | `app/interfaces/api/routes/frontend.py` |
| `GET /api/v1/health/` | `app/interfaces/api/routes/health.py` |

Public showcase использует UoW в роутере: `ShowcaseService` + `OfferService` внутри `async with uow`.

## Слои

`interfaces → application → domain ← infrastructure`

- Commands: `app/application/services/*_commands.py` (`GetShowcaseCommand`, `ListOffersCommand`, …)
- DI: `app/core/di/containers.py` — `Container`, wiring для роутов и `app.app`
- Исключения: `EntityNotFoundError` → `app/core/exception_handlers.py`

## Локальная среда

- App: `http://localhost:8002` (compose: `8002:8000`)
- Postgres: `localhost:5433`
- Seed: `scripts/seed.py` (демо `slug=demo`)
- `make up`, `make test`, `uv sync`

## Правила проекта

- Сервисы принимают `Command`, не `dict` и не HTTP-схемы
- Роутер — только оркестрация; бизнес-логика в application
- Новый use-case → unit-тест в `tests/unit/`; изменение API → integration в `tests/integration/`
- Миграции — только по явной просьбе пользователя

## Roadmap

Планы production-ready фич (Redis, JWT Admin API, аналитика) — `plan.md`.
