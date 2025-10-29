# src/database/database_setup.py

import sqlite3
import os

DATABASE_FILE = "story_database.db"

def create_database():
    """
    Cria o arquivo do banco de dados SQLite e as tabelas necessárias.
    """
    db_path = os.path.join(os.path.dirname(__file__), DATABASE_FILE)
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # Tabela para Histórias (opcional, se quisermos salvar histórias inteiras)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS historias (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                titulo TEXT NOT NULL,
                data_criacao DATETIME DEFAULT CURRENT_TIMESTAMP
            );
        """)

        # Tabela para Cenários
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS cenarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                historia_id INTEGER,
                descricao TEXT NOT NULL,
                FOREIGN KEY (historia_id) REFERENCES historias (id)
            );
        """)

        # Tabela para Escolhas
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS escolhas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                cenario_id INTEGER,
                opcao TEXT NOT NULL,
                proximo_cenario_id INTEGER, -- Pode apontar para o próximo cenário ou ser nulo para finais
                FOREIGN KEY (cenario_id) REFERENCES cenarios (id)
            );
        """)

        # Tabela para Histórico do Jogador (para registrar as escolhas feitas)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS historico_jogador (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                sessao_id TEXT NOT NULL, -- Um ID único para cada sessão de jogo
                historia_id INTEGER,
                cenario_id INTEGER,
                escolha_id INTEGER,
                momento DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (historia_id) REFERENCES historias (id),
                FOREIGN KEY (cenario_id) REFERENCES cenarios (id),
                FOREIGN KEY (escolha_id) REFERENCES escolhas (id)
            );
        """)

        conn.commit()
        print(f"Banco de dados \'{DATABASE_FILE}\' e tabelas criadas com sucesso.")

    except sqlite3.Error as e:
        print(f"Erro ao criar o banco de dados: {e}")
    finally:
        if conn:
            conn.close()

if __name__ == "__main__":
    create_database()

