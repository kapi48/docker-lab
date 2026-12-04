# Завдання 3. Мережа з кількох контейнерів

Система з трьох контейнерів:

| Сервіс     | Технологія         | Порт на хості | Опис                                              |
|------------|--------------------|---------------|---------------------------------------------------|
| `frontend` | Nginx + HTML/JS    | 8080          | Сторінка зі списком товарів, бере дані з `/api`   |
| `backend`  | Python Flask       | 5000          | REST API: `GET /api/products`, `GET /api/health`  |
| `db`       | PostgreSQL 16      | 5432          | Таблиця `products`, дані у volume `pg_data`       |

## Як це працює

1. Браузер відкриває `http://localhost:8080` і отримує `index.html` від Nginx.
2. JS на сторінці робить `fetch("/api/products")`. Nginx проксує запит на `http://backend:5000`.
3. Backend підключається до БД за мережевим ім'ям контейнера `db` (змінна `DB_HOST=db`).
4. Усі сервіси в одній bridge-мережі `app_net`, тому бачать один одного за іменами.

Конфігурація (логін і пароль БД, порти) лежить у файлі `.env`.

## Запуск

```bash
docker compose up --build -d
```

- Frontend: http://localhost:8080
- API: http://localhost:5000/api/products

## Healthcheck

Кожен контейнер має healthcheck: `pg_isready` для БД, `/api/health` для backend, `wget` для frontend. Backend стартує тільки після того, як БД стала healthy, а frontend — після backend.

```bash
docker compose ps
```

У колонці STATUS має бути `(healthy)`.

## Логи

```bash
docker compose logs              # логи всіх сервісів
docker logs task3-multi-backend-1 # логи одного контейнера
docker compose logs -f backend   # стежити в реальному часі
```

Backend пише в лог кожен запит до `/api/products`.

## Зупинка

```bash
docker compose down      # зупинити
docker compose down -v   # зупинити і видалити дані БД
```
