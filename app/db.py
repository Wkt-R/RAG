import psycopg


def check_db(database_url: str, timeout: int = 2) -> bool:
    """Zwraca True, jeśli da się połączyć z bazą i wykonać proste zapytanie."""
    try:
        with psycopg.connect(database_url, connect_timeout=timeout) as conn:
            conn.execute("SELECT 1")
        return True
    except psycopg.Error:
        return False
