# Завдання 1. Web + Database

Flask-сервіс з ендпоінтом `/users` і база PostgreSQL в окремих контейнерах.

- `app/` — Flask-застосунок і його Dockerfile
- `init.sql` — створює таблицю `users` і тестових користувачів при першому запуску БД
- `docker-compose.yml` — сервіси `web` і `db` у спільній мережі `app_net`, дані БД у volume `db_data`

Налаштування БД передаються у `web` через змінні оточення `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`.

## Запуск

```bash
docker compose up --build
curl http://localhost:5000/users
```

Зупинка: `docker compose down` (з `-v`, щоб видалити і дані БД).
