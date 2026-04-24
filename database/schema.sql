CREATE TABLE products (
    id UUID PRIMARY KEY,
    name TEXT,
    origin TEXT,
    created_at TIMESTAMP
);

CREATE TABLE product_history (
    id SERIAL PRIMARY KEY,
    product_id UUID,
    location TEXT,
    handler TEXT,
    timestamp TIMESTAMP
);