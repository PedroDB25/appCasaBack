import sqlite3
from sections.shared.app.logger import logger

DB_PATH = "./resources/db/database.sqlite3"



class ConnectionDB:

    def get_connection(self) -> sqlite3.Connection:
        _conn = sqlite3.connect(DB_PATH)
        _conn.row_factory = sqlite3.Row  # para acceder a columnas por nombre
        return _conn
    
    def test_connection(self) -> bool:
        _conn = None
        try:
            _conn = self.get_connection()
            cursor = _conn.cursor()
            cursor.execute("SELECT sqlite_version()")
            logger.info("Conexión exitosa a SQLite versión: %s", cursor.fetchone()[0])
            return True
        except sqlite3.Error as e:
            raise Exception(f"Error al conectar a la base de datos: {e}")
        finally:
            if _conn:
                _conn.close()

if __name__ == "__main__":
    conn = ConnectionDB()
    conn.test_connection()

