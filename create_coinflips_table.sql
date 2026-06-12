-- Создание таблицы coinflips
CREATE TABLE IF NOT EXISTS coinflips (
    id SERIAL PRIMARY KEY,
    result VARCHAR(50) NOT NULL,
    timestamp TIMESTAMP NOT NULL,
    flip_number INTEGER NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Индекс для быстрого поиска по flip_number
CREATE INDEX IF NOT EXISTS idx_coinflips_flip_number ON coinflips(flip_number);

-- Индекс для поиска по timestamp
CREATE INDEX IF NOT EXISTS idx_coinflips_timestamp ON coinflips(timestamp);
