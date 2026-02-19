# Activity Tracker

Система мониторинга активности пользователя за компьютером.

Отвечает на вопрос: **«Чем я занимался за компьютером и сколько времени на это ушло?»**

---

## Из чего состоит проект

Проект — **монорепа**: все компоненты живут в одном репозитории.
Это позволяет менять контракты данных и код одновременно, не ломая совместимость.

```
activity-tracker/
│
├── agent/               ← Windows-агент (Python)
│   │                      Отслеживает: какие приложения открыты,
│   │                      какое окно активно, сколько времени в каждом.
│   │                      Состоит из ДВУХ частей:
│   │                        • service.exe  — Windows Service (хранение, отправка)
│   │                        • satellite.exe — User-session (сбор данных)
│   │                      Подробнее: agent/README.md
│   │
│   ├── src/
│   │   ├── collectors/  ← Сборщики данных (open + active)
│   │   ├── transport/   ← Named Pipe + HTTP отправка
│   │   ├── aggregator/  ← Свёртка событий в минутные интервалы
│   │   ├── storage/     ← SQLite для offline-буфера
│   │   ├── core/        ← Конфиг, модели данных, логирование
│   │   └── utils/       ← Обёртки над Windows API
│   └── tests/           ← Тесты агента
│
├── server/              ← Серверная часть (Python, FastAPI + PostgreSQL)
│   │                      Принимает данные от агентов и расширений,
│   │                      строит сессии, формирует отчёты.
│   ├── src/
│   │   ├── api/         ← REST API + WebSocket
│   │   ├── services/    ← Бизнес-логика (session builder, merge, categories)
│   │   ├── models/      ← Модели БД и Pydantic-схемы
│   │   ├── db/          ← PostgreSQL: подключение, миграции
│   │   └── workers/     ← Фоновые задачи
│   └── tests/
│
├── dashboard/           ← Веб-интерфейс (React + TypeScript)
│   │                      Показывает: timeline, графики, отчёты.
│   └── src/
│       ├── pages/       ← Страницы (Dashboard, Timeline, Reports)
│       ├── components/  ← UI-компоненты (графики, таблицы)
│       ├── api/         ← Клиент для REST API + WebSocket
│       └── hooks/       ← React-хуки для работы с данными
│
├── browser-extension/   ← Расширение для Chrome и Яндекс.Браузера
│   │                      Отслеживает: какие сайты открыты, какой URL активен.
│   │                      Agent видит "Chrome", Extension видит "github.com".
│   └── src/
│       ├── background/  ← Service Worker (сбор + отправка)
│       ├── popup/       ← Popup окно при клике на иконку
│       └── shared/      ← Общие утилиты
│
├── shared/              ← Контракты данных (JSON Schema)
│   └── api-types/       ← Форматы запросов/ответов между компонентами
│                          Это "закон": agent, server и extension
│                          должны соответствовать этим схемам.
│
├── docs/                ← Документация архитектуры
│   └── architecture.md  ← Обзор системы
│
└── docker-compose.yml   ← PostgreSQL + Redis для разработки
```

---

## Как начать разработку

### Что нужно установить

1. **Python 3.11+** — https://python.org (при установке: ☑ Add to PATH)
2. **Git** — https://git-scm.com
3. **PyCharm Community** — https://jetbrains.com/pycharm/download/
4. **Docker Desktop** — https://docker.com (для PostgreSQL на сервере, позже)
5. **Node.js 18+** — https://nodejs.org (для dashboard и extension, позже)

### Быстрый старт (agent)

```bash
# Перейти в папку агента
cd agent

# Создать виртуальное окружение (изолированный "мирок" для зависимостей)
python -m venv venv

# Активировать виртуальное окружение
# Windows (cmd):
venv\Scripts\activate
# Windows (PowerShell):
venv\Scripts\Activate.ps1

# Установить зависимости
pip install -r requirements.txt

# Запустить тесты
pytest tests/ -v
```

---

## Архитектура (коротко)

```
[Agent]  ──── minute intervals ────►  [Server]  ◄──── [Extension]
                                          │
                                          ▼
                                     [Dashboard]
```

- **Agent** считает: какие приложения открыты и сколько времени активны
- **Extension** считает: на каких сайтах и сколько времени
- **Server** склеивает данные, строит сессии, формирует отчёты
- **Dashboard** показывает красивые графики

Подробнее: [docs/architecture.md](docs/architecture.md)

---

## Git: правила работы

```bash
# Создать ветку для задачи
git checkout -b feature/agent-collectors

# Сделать коммит
git add .
git commit -m "feat(agent): add OpenCollector with window enumeration"

# Формат коммита: тип(область): описание
# Типы: feat (новое), fix (баг), docs (документация), refactor, test
```
