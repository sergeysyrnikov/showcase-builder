# Showcase Builder Service

**Демо-видео проекта находятся в директории `docs/demo_video/`**

Проект запускается одной командой: **`make up`**. 
Для доступа к админ-панели необходимо задать ключ администратора (`APP_ADMIN_API_KEY`) в файле `.env` (пример в `.env.example`).

Сервис **конструктора витрин** для вебмастеров: настройка дизайна витрины займов, хранение офферов в PostgreSQL и отдача публичного API + статического HTML-клиента для рендера страницы.

## Стек и инструменты

- **Python** 3.14, **FastAPI**, **Pydantic v2**, **SQLAlchemy 2.0** (async), **Alembic**
- Наблюдаемость: **Prometheus** (`/metrics`), опционально **Sentry**
- Зависимости и окружение: **`uv`** (`uv sync`, `uv run`)
- Локальный запуск: **Docker Compose** (`make up`)

## Быстрый старт

```bash
cp .env.example .env
make up
```

После старта:

| Что | URL |
|-----|-----|
| API root | http://localhost:8002/api/v1/ |
| Health | http://localhost:8002/api/v1/health/ |
| Public API (витрина) | http://localhost:8002/api/v1/public/showcase/demo |
| HTML-витрина | http://localhost:8002/demo |
| Metrics | http://localhost:8002/metrics |

Миграции и демо-данные применяются контейнером `showcase_builder_migrations` (`alembic upgrade head` + `scripts/seed.py`).

## Домен

| Сущность | Назначение |
|----------|------------|
| **Showcase** | Витрина: `slug`, настройки цветов/шрифтов/текстов, баннеры, tracking domain |
| **Offer** | Оффер МФО: ставки, суммы, сроки, логотипы, USP, ссылка на переход |

## API (текущий MVP)

- `GET /api/v1/public/showcase/{slug_or_domain}` — витрина + список офферов (Public API)
- `GET /` и `GET /{slug}` — статический HTML (`app/templates/index.html`)
- `GET /api/v1/health/` — liveness
- `GET /api/v1/` — корневой эндпойнт сервиса
- `GET /admin` — статический HTML админки (`app/templates/admin.html`)
- `GET /api/v1/admin/*` — Admin API (защищено `X-API-KEY`)

Admin API и базовая авторизация по ключу реализованы. Поддержка кастомного кода (счётчики/пиксели) и импорт офферов из Widgetmarket интегрированы.

## Архитектура и код

Слои (clean architecture):

| Слой | Путь | Назначение |
|------|------|------------|
| Domain | `app/domain/` | модели `Showcase`, `Offer`, интерфейсы репозиториев, UoW, исключения |
| Application | `app/application/` | `ShowcaseService`, `OfferService`, `Command` DTO |
| Infrastructure | `app/infrastructure/` | ORM, репозитории, `SqlAlchemyUnitOfWork` |
| Interfaces | `app/interfaces/` | HTTP-роутеры, Pydantic-схемы, HTML-шаблон |
| Core | `app/core/` | DI, настройки, логирование, exception handlers |

Зависимости: `interfaces → application → domain ← infrastructure` (инфраструктура не импортируется в application/domain).

## Разработка

```bash
make test          # pytest + coverage
make lint          # flake8, black, isort
make format        # автоформатирование
make logs          # логи контейнеров
make shell         # shell в app-контейнере
```

Переменные окружения — `.env.example`. PostgreSQL с хоста: `localhost:5433`.

## Тесты

- Юнит-тесты сервисов, репозиториев, схем: `tests/unit/`
- Интеграционные тесты API: `tests/integration/`

Краткий контекст для ассистентов: **`AGENTS.md`**.
