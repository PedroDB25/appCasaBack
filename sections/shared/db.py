import sqlite3

DB_PATH = "database.sqlite3"

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # para acceder a columnas por nombre
    return conn

def test_connection():
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT sqlite_version();")
        version = cursor.fetchone()[0]
        print(f"Conexión exitosa a SQLite versión: {version}")
    except sqlite3.Error as e:
        print(f"Error al conectar a la base de datos: {e}")
    finally:
        if conn:
            conn.close()

if __name__ == "__main__":
    test_connection()