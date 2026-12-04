CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL
);

INSERT INTO users (name, email) VALUES
    ('Іван Петренко', 'ivan@example.com'),
    ('Олена Коваль', 'olena@example.com'),
    ('Андрій Шевченко', 'andrii@example.com');
