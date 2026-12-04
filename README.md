# Docker: лабораторна робота

| Папка                            | Завдання                          |
|----------------------------------|-----------------------------------|
| [task1-web-db](task1-web-db)     | Web + Database                    |
| [task2-gateway](task2-gateway)   | API Gateway + Microservice        |
| [task3-multi](task3-multi)       | Мережа з кількох контейнерів      |

Кожне завдання запускається окремо з його папки:

```bash
cd task1-web-db
docker compose up --build
```

Перед запуском наступного завдання зупиніть попереднє (`docker compose down`), бо деякі порти збігаються.
