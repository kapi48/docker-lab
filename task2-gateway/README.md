# Завдання 2. API Gateway + Microservice

- `gateway/` — Nginx, приймає запити на порту 80 і перенаправляє `/api/*` на сервіс A
- `service-a/` — Flask-сервіс з ендпоінтом `/info`
- Обидва контейнери в bridge-мережі `gateway_net`, Nginx звертається до сервісу за іменем `service-a`

Назовні відкритий тільки порт gateway, сервіс A доступний лише всередині мережі.

## Запуск

```bash
docker compose up --build
curl http://localhost/api/info
```

Відповідь:

```json
{"hostname": "...", "service": "Service A", "status": "ok"}
```

Те саме можна відкрити в браузері: http://localhost/api/info
