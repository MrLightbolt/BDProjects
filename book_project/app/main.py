from fastapi import FastAPI, Request, Query
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import sqlite3
import os

app = FastAPI()
templates = Jinja2Templates(directory="app/templates")

DB_PATH = 'data/books.db'
SCHEMA_PATH = 'schema.sql'

# Функция для инициализации БД
def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    
    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='products'")
    if not cursor.fetchone():
        print("Инициализация базы данных...")
        with open(SCHEMA_PATH, 'r', encoding='utf-8') as f:
            conn.executescript(f.read())
        conn.commit()
    conn.close()


init_db()

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

@app.get("/")
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/search")
async def search(request: Request, q: str = Query(...)):
    db = get_db()
    query = f"%{q}%"
    products = db.execute("""
        SELECT p.id, p.canonical_name, p.author, p.image_url, MIN(o.price) as min_price 
        FROM products p
        JOIN offers o ON p.id = o.product_id
        WHERE p.canonical_name LIKE ? OR p.author LIKE ?
        GROUP BY p.id
    """, (query, query)).fetchall()
    return templates.TemplateResponse("index.html", {"request": request, "products": products, "q": q})

@app.get("/product/{product_id}")
async def get_product(request: Request, product_id: int):
    db = get_db()
    product = db.execute("SELECT * FROM products WHERE id = ?", (product_id,)).fetchone()
    offers = db.execute("SELECT * FROM offers WHERE product_id = ? ORDER BY price ASC", (product_id,)).fetchall()
    return templates.TemplateResponse("product.html", {"request": request, "product": product, "offers": offers})