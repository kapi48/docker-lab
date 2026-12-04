CREATE TABLE IF NOT EXISTS products (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    price NUMERIC(10, 2) NOT NULL
);

INSERT INTO products (name, price) VALUES
    ('Ноутбук', 32000.00),
    ('Мишка', 450.00),
    ('Клавіатура', 1200.00),
    ('Монітор', 7800.00);
