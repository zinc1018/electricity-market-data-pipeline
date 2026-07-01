CREATE TABLE IF NOT EXISTS normalized_intervals (
    id INTEGER PRIMARY KEY,
    interval_start TEXT NOT NULL UNIQUE,
    market_region TEXT NOT NULL,
    price_per_mwh REAL NOT NULL,
    load_mw REAL NOT NULL,
    generation_mw REAL NOT NULL,
    import_limit_mw REAL NOT NULL,
    export_limit_mw REAL NOT NULL
);

CREATE TABLE IF NOT EXISTS exception_records (
    id INTEGER PRIMARY KEY,
    raw_interval_start TEXT,
    raw_market_region TEXT,
    raw_price_per_mwh TEXT,
    raw_load_mw TEXT,
    raw_generation_mw TEXT,
    raw_import_limit_mw TEXT,
    raw_export_limit_mw TEXT,
    reason TEXT NOT NULL
);
