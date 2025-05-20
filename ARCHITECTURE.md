CREATE TYPE transaction_type AS ENUM ('BET', 'WIN', 'REFUND');

CREATE TABLE transactions (
    id TEXT PRIMARY KEY,
    user_id TEXT,
    type transaction_type,
    amount NUMERIC,
    currency TEXT,
    game_id TEXT,
    created_at TIMESTAMP DEFAULT now()
);