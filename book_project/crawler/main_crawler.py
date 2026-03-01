import sqlite3
import re
import time
import os
import random
from bs4 import BeautifulSoup
from curl_cffi import requests as curl_requests
from rapidfuzz import fuzz

DB_PATH = "data/books.db"
LIMIT_PER_SITE = 1500


TOPICS = [
    "Программирование", "Психология", "История", "Фантастика", 
    "Детектив", "Классика", "Бизнес", "Наука", "Искусство", 
    "Философия", "Медицина", "Кулинария", "Детские книги", "Приключения"
]

class BaseScraper:
    def __init__(self):
        self.session = curl_requests.Session(impersonate="chrome110")
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36",
        }
        # Множество для отслеживания уже посещенных URL в рамках одного запуска
        self.seen_urls = set()

    def save_raw_offer(self, b):
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO offers (website_name, price, url, raw_title, raw_author, raw_isbn, raw_description, raw_image_url)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (b['website'], b['price'], b['url'], b['title'], b['author'], b['isbn'], b['desc'], b['img']))
        conn.commit()
        conn.close()

# Парсер Labirint
class LabirintScraper(BaseScraper):
    def scrape_all(self):
        count = 0
        random.shuffle(TOPICS) 
        
        for topic in TOPICS:
            if count >= LIMIT_PER_SITE: break
            print(f"[*] Labirint: Начинаем поиск по теме '{topic}'")
            
            page = 1
            while count < LIMIT_PER_SITE:
                url = f"https://www.labirint.ru/search/{topic}/?stype=0&page={page}"
                try:
                    resp = self.session.get(url, timeout=20)
                    soup = BeautifulSoup(resp.text, 'html.parser')
                    links = [f"https://www.labirint.ru{a['href']}" for a in soup.find_all('a', href=re.compile(r'/books/\d+/'))]
                    links = list(dict.fromkeys(links))

                    if not links: break 

                    for link in links:
                        if count >= LIMIT_PER_SITE: break
                        if link in self.seen_urls: continue
                        
                        try:
                            print(f"  [{count+1}/{LIMIT_PER_SITE}] Labirint: {link}")
                            item_soup = BeautifulSoup(self.session.get(link, timeout=20).text, 'html.parser')
                            
                            
                            title = item_soup.title.text.split(' - ')[0].replace('Книга:', '').strip() if item_soup.title else "Без названия"
                            
                            
                            author, isbn, desc = "Неизвестен", None, ""
                            meta = item_soup.find('meta', {'itemprop': 'description'})
                            if meta:
                                c = meta['content']
                                a_m = re.search(r'Автор:\s*([^.]+)', c); author = a_m.group(1).strip() if a_m else author
                                isbn_m = re.findall(r'ISBN\s*([\d\s,\-–]+)', c, re.IGNORECASE)
                                if isbn_m: isbn = "".join(re.findall(r'\d+', isbn_m[0].split(',')[0]))
                            
                            ann = item_soup.find('div', id='annotation')
                            if ann:
                                cont = ann.find('div', class_=re.compile(r'_wrapper|_content'))
                                if cont: desc = cont.get_text(separator="\n", strip=True).split("Свернуть")[0].strip()

                            
                            price = 0.0
                            p_cont = item_soup.find('div', class_=re.compile(r'^_prices'))
                            if p_cont:
                                p_div = p_cont.find('div', class_=re.compile(r'rubl'))
                                if p_div: price = float("".join(re.findall(r'\d+', p_div.get_text())))

                            img = item_soup.find('img', class_=re.compile(r'_image|_img'))
                            img_url = img.get('src') if img else ""

                            self.save_raw_offer({
                                'website': 'Labirint', 'url': link, 'price': price,
                                'title': title, 'author': author, 'isbn': isbn, 'desc': desc, 'img': img_url
                            })
                            self.seen_urls.add(link)
                            count += 1
                            time.sleep(1.2)
                        except: continue
                    page += 1
                except: break

# Парсер Chitai-gorod
class ChitaiScraper(BaseScraper):
    def scrape_all(self):
        count = 0
        random.shuffle(TOPICS)
        
        for topic in TOPICS:
            if count >= LIMIT_PER_SITE: break
            print(f"[*] Chitai: Начинаем поиск по теме '{topic}'")
            
            page = 1
            while count < LIMIT_PER_SITE:
                url = f"https://www.chitai-gorod.ru/search?phrase={topic}&page={page}"
                try:
                    resp = self.session.get(url, timeout=20)
                    soup = BeautifulSoup(resp.text, 'html.parser')
                    raw_links = [a['href'] for a in soup.find_all('a', href=re.compile(r'/product/'))]
                    links = list(dict.fromkeys(["https://www.chitai-gorod.ru" + l if not l.startswith('http') else l for l in raw_links]))
                    
                    if not links: break

                    for link in links:
                        if count >= LIMIT_PER_SITE: break
                        if link in self.seen_urls: continue
                        
                        try:
                            print(f"  [{count+1}/{LIMIT_PER_SITE}] Chitai: {link}")
                            item_soup = BeautifulSoup(self.session.get(link, timeout=20).text, 'html.parser')
                            
                            title, author = "Без названия", "Неизвестен"
                            meta = item_soup.find('meta', {'name': 'description'})
                            if meta:
                                match = re.search(r'Книга\s+(.*?)\s+\((.*?)\)', meta['content'])
                                if match: title, author = match.group(1).strip(), match.group(2).strip()

                            isbn_tag = item_soup.find('span', {'itemprop': 'isbn'})
                            isbn = "".join(re.findall(r'\d+', isbn_tag.get_text())) if isbn_tag else None

                            desc_tag = item_soup.find('article', class_='product-detail-page__detail-text')
                            desc = desc_tag.get_text(separator="\n", strip=True) if desc_tag else ""

                            price_meta = item_soup.find('meta', {'itemprop': 'price'})
                            price = float(price_meta['content']) if price_meta else 0.0

                            img_meta = item_soup.find('meta', {'property': 'og:image'})
                            img = img_meta['content'] if img_meta else ""

                            self.save_raw_offer({
                                'website': 'Chitai-Gorod', 'url': link, 'price': price,
                                'title': title, 'author': author, 'isbn': isbn, 'desc': desc, 'img': img
                            })
                            self.seen_urls.add(link)
                            count += 1
                            time.sleep(4.5) 
                        except: continue
                    page += 1
                except: break

# Дедупликатор
def normalize_text(text):
    if not text: return ""
    return "".join(re.findall(r'[a-zа-я0-9]', text.lower()))

def deduplicate(db_path):
    print("\n[3/3] Запуск дедупликации...")
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("SELECT id, raw_title, raw_author, raw_isbn, raw_description, raw_image_url FROM offers WHERE product_id IS NULL")
    new_offers = cur.fetchall()
    
    for off_id, r_title, r_author, r_isbn, r_desc, r_img in new_offers:
        product_id = None
        norm_title = normalize_text(r_title)
        norm_author = normalize_text(r_author)
        
        cur.execute("SELECT id, canonical_name, author, isbn FROM products")
        existing = cur.fetchall()
        for p_id, p_name, p_author, p_isbn in existing:
            if norm_title == normalize_text(p_name) and fuzz.ratio(norm_author, normalize_text(p_author)) > 85:
                product_id = p_id; break
        
        if not product_id and r_isbn:
            cur.execute("SELECT id FROM products WHERE isbn = ?", (r_isbn,))
            res = cur.fetchone(); product_id = res[0] if res else None
            
        if not product_id:
            cur.execute("INSERT INTO products (canonical_name, author, description, isbn, image_url) VALUES (?, ?, ?, ?, ?)",
                        (r_title, r_author, r_desc, r_isbn, r_img))
            product_id = cur.lastrowid
            
        cur.execute("UPDATE offers SET product_id = ? WHERE id = ?", (product_id, off_id))
    conn.commit()
    conn.close()

if __name__ == "__main__":
    # Сбор "сырых" данных
    print("--- Сбор данных начат ---")
    LabirintScraper().scrape_all()
    ChitaiScraper().scrape_all()
    
    # Дедупликация для всех новых записей
    deduplicate(DB_PATH)
    print("--- Сбор и очистка завершены ---")