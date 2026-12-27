# Iris classification service

Веб-сервис для ML-модели классификации ирисов: FastAPI (backend) + Vue 3 (frontend) + Docker.

## Запуск одной командой (prod)

```bash
docker compose up -d --build
```

Приложение откроется на http://localhost (или на IP сервера).
Порт backend наружу не публикуется: к нему обращается только frontend (nginx проксирует `/api`).
Если порт 80 занят, запустите с другим портом: `HTTP_PORT=8081 docker compose up -d --build`.

## Режим разработки (dev)

```bash
docker compose -f docker-compose.dev.yml up --build
```

- frontend: http://localhost:8080
- backend: http://localhost:8000 (документация: http://localhost:8000/docs)

## Переобучение модели

```bash
cd backend
python -m venv .venv
.venv/Scripts/activate        # Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
cd ..
python ml/train.py
```

Модели сохраняются в `backend/src/models/` (`logreg_model.pkl`, `encoder.pkl`) и должны лежать в репозитории.

## Структура

```
ml/train.py          обучение модели
backend/             FastAPI-сервис
frontend/            Vue 3 + Tailwind 3
docker-compose.yml        prod (основная версия)
docker-compose.dev.yml    dev
```
