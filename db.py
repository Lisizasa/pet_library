import psycopg2
from psycopg2 import sql
from psycopg2.extras import RealDictCursor
from config import DB_CONFIG, ADMIN_DB_CONFIG


def get_conn():
    return psycopg2.connect(**DB_CONFIG)


'''Создание базы данных'''


def create_db():
    try:
        # Подключаемся к системной БД postgres
        conn = psycopg2.connect(**ADMIN_DB_CONFIG)
        conn.autocommit = True  # ← ВКЛЮЧАЕМ ДО ВСЕХ ЗАПРОСОВ!

        with conn.cursor() as cur:
            cur.execute(
                "SELECT 1 FROM pg_database WHERE datname = %s",
                (DB_CONFIG['database'],)
            )
            exists = cur.fetchone()

            if not exists:
                cur.execute(
                    sql.SQL("CREATE DATABASE {}").format(
                        sql.Identifier(DB_CONFIG['database'])
                    )
                )

        conn.close()  # Закрываем соединение
    except psycopg2.Error as e:
        print(f"Ошибка при создании базы данных: {e}")
        raise


'''Инициализация таблиц'''
def init_tables():
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                        CREATE TABLE IF NOT EXISTS genres (
                            id SERIAL PRIMARY KEY,
                            name TEXT UNIQUE NOT NULL
                        )
                        """)
            cur.execute("""
                        CREATE TABLE IF NOT EXISTS books (
                        id SERIAL PRIMARY KEY,
                        name TEXT UNIQUE NOT NULL,
                        author TEXT,
                        year INTEGER,
                        genre_id INTEGER REFERENCES genres(id) ON DELETE SET NULL,
                        is_read BOOLEAN DEFAULT FALSE,
                        added_at TIMESTAMP DEFAULT NOW())
                        """)
            cur.execute("""
                            CREATE INDEX IF NOT EXISTS idx_books_author ON books(author)
                        """)  # индекс по автору
            cur.execute("""
                            CREATE INDEX IF NOT EXISTS idx_books_added_at ON books(added_at DESC)
                        """)  # индекс по дате добавления


def init_database():
    create_db()
    init_tables()


'''Таблица жанров'''
def add_genre(name):
    with get_conn() as conn:  # открывает соединение
        with conn.cursor() as cur:  # курсор - инструмент для запросов
            cur.execute(
                "INSERT INTO genres (name) VALUES (%s) ON CONFLICT (name) DO NOTHING",
                (name,)
            )


def get_all_genres():
    with get_conn() as conn:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:  # результат в виде словарей
            cur.execute("SELECT * FROM genres ORDER BY name")
            return cur.fetchall()  # извлечение строк


def delete_genre(genre_id):
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute("DELETE FROM genres WHERE id = %s", (genre_id,))


'''Таблица с книгами'''
def add_book(title, author, year, genre_name=None):
    genre_id = None
    if genre_name:
        with get_conn() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT id FROM genres WHERE name = %s", (genre_name,))
                result = cur.fetchone()
                if result:
                    genre_id = result[0]
                else:
                    print(f"Жанр '{genre_name}' не найден. Книга будет добавлена без жанра.")

    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute("INSERT INTO books (name, author, year, genre_id) VALUES (%s, %s, %s, %s)",
                        (title, author, year, genre_id)
            )


def get_books(filters=None):
    with get_conn() as conn:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            query = """
                    SELECT b.*, g.name as genre_name 
                    FROM books b
                    LEFT JOIN genres g ON b.genre_id = g.id
                    WHERE 1=1
                    """
            params = []

            if filters:
                if 'author' in filters:
                    query += " AND b.author ILIKE %s"  # запрос в любом регистре
                    params.append(f'%{filters["author"]}%')  # поиск по подстроке
                if 'genre' in filters:
                    query += " AND g.name = %s"
                    params.append(filters['genre'])
                if 'is_read' in filters:
                    query += " AND b.is_read = %s"
                    params.append(filters['is_read'])

            query += " ORDER BY b.added_at DESC"
            cur.execute(query, params)
            return cur.fetchall()


def mark_as_read(book_id):
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "UPDATE books SET is_read = TRUE WHERE id = %s",
                (book_id,)
            )


def delete_book(book_id):
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute("DELETE FROM books WHERE id = %s", (book_id,))
