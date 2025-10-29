# src/database/db_connection.py

import sqlite3
import os

class DBConnection:
    """
    Gerencia a conexão com o banco de dados SQLite.
    """
    DATABASE_FILE = "story_database.db"

    def __init__(self):
        self.db_path = os.path.join(os.path.dirname(__file__), self.DATABASE_FILE)
        self.conn = None

    def __enter__(self):
        """
        Abre a conexão com o banco de dados. Usado com \'with\' statement.
        """
        try:
            self.conn = sqlite3.connect(self.db_path)
            self.conn.row_factory = sqlite3.Row # Para retornar linhas como dicionários
            return self.conn
        except sqlite3.Error as e:
            print(f"Erro ao conectar ao banco de dados: {e}")
            raise

    def __exit__(self, exc_type, exc_val, exc_tb):
        """
        Fecha a conexão com o banco de dados. Usado com \'with\' statement.
        """
        if self.conn:
            self.conn.close()

# Exemplo de uso (opcional, para testes rápidos)
if __name__ == "__main__":
    from database_setup import create_database
    create_database() # Garante que o DB está criado

    with DBConnection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type=\'table\';")
        tables = cursor.fetchall()
        print("Tabelas no banco de dados:", [table[\'name\'] for table in tables])

