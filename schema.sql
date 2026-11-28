CREATE TABLE clients  (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name TEXT NOT NULL UNIQUE CHECK ( length(trim(name))> 0),
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE plans (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    client_id BIGINT NOT NULL REFERENCES clients(id),
    name VARCHAR(50) NOT NULL CHECK ( length(trim(name))> 0),
    price_kobo BIGINT NOT NULL CHECK (price_kobo > 0),
    duration_hours INTEGER NOT NULL CHECK (duration_hours > 0) ,
    speed_limit_mbps DECIMAL(10, 2) NOT NULL CHECK ( Speed_limit_mbps > 0),
UNIQUE (client_id, name)
);

CREATE TABLE vouchers (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
plan_id BIGINT NOT NULL REFERENCES plans(id),
    client_id BIGINT NOT NULL REFERENCES clients(id),
voucher_status text CHECK  (voucher_status IN ('available', 'sold', 'active', 'expired', 'revoked'))
 NOT NULL DEFAULT 'available',
username VARCHAR(64) NOT NULL ,
    password VARCHAR(64) NOT NULL,
created_at TIMESTAMPTZ NOT NULL DEFAULT now (),
activated_at TIMESTAMPTZ  NULL,
expires_at TIMESTAMPTZ  NULL,
    sold_to_telegram_id BIGINT NULL,
sold_at TIMESTAMPTZ  NULL,
UNIQUE (client_id, username)
);

CREATE TABLE transactions (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    voucher_id BIGINT  NULL UNIQUE REFERENCES vouchers(id) ,
    plan_id BIGINT NOT NULL REFERENCES plans(id),
    client_id BIGINT NOT NULL REFERENCES clients(id),
    telegram_id BIGINT NOT NULL ,
     reference TEXT NOT NULL UNIQUE,
    amount_kobo  BIGINT NOT NULL CHECK (amount_kobo > 0),
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
   paid_at TIMESTAMPTZ ,
   transaction_status TEXT CHECK( transaction_status IN ('pending', 'paid', 'completed','failed')) NOT NULL DEFAULT 'pending',
 CONSTRAINT  paid_requires_paid_at  CHECK ( transaction_status NOT IN ( 'paid', 'completed') OR paid_at IS NOT NULL )
);

--Fast lookup for a Telegram user's purchase history
CREATE INDEX idx_vouchers_telegram_id ON vouchers (sold_to_telegram_id) WHERE sold_to_telegram_id IS NOT NULL; 

--Fast lookup for grabbing an unsold voucher
CREATE INDEX idx_vouchers_available ON vouchers (plan_id) WHERE voucher_status = 'available';

--Fast lookup for user transactions
CREATE INDEX idx_transactions_client_telegram ON transactions (client_id, telegram_id);