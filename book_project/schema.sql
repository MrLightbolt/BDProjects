CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    canonical_name TEXT NOT NULL,
    author TEXT,
    description TEXT,
    isbn TEXT UNIQUE,
    image_url TEXT
);

CREATE TABLE IF NOT EXISTS offers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_id INTEGER,
    website_name TEXT,
    price REAL,
    url TEXT,
    date_parsed DATETIME DEFAULT CURRENT_TIMESTAMP,
    raw_title TEXT,
    raw_author TEXT,
    raw_isbn TEXT,
    raw_description TEXT,
    raw_image_url TEXT,
    FOREIGN KEY (product_id) REFERENCES products (id)
);