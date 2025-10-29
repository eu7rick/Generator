# Gerador de Histórias Interativas com Gemini

Este projeto é um gerador de histórias interativas que utiliza a API Gemini para criar narrativas dinâmicas e personalizadas. Os jogadores podem fazer escolhas que influenciam o desenrolar da história, tornando cada jogada única.

## Estrutura do Projeto

```
gerador_historias_gemini/
├── src/
│   ├── models/
│   │   ├── character.py
│   │   ├── scenario.py
│   │   ├── choice.py
│   │   ├── history.py
│   │   └── story.py
│   ├── api/
│   │   └── gemini_api.py
│   ├── database/
│   │   ├── database_setup.py
│   │   └── db_connection.py
│   └── __init__.py
├── main.py
├── requirements.txt
├── .env
└── README.md
```

## Configuração

1.  **Clone o repositório:**

    ```bash
    git clone <URL_DO_REPOSITORIO>
    cd gerador_historias_gemini
    ```

2.  **Crie e ative um ambiente virtual (recomendado):**

    ```bash
    python -m venv venv
    source venv/bin/activate  # Linux/macOS
    # venv\Scripts\activate   # Windows
    ```

3.  **Instale as dependências:**

    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure sua chave da API Gemini:**

    Crie um arquivo `.env` na raiz do projeto e adicione sua chave da API Gemini:

    ```
    GEMINI_API_KEY=SUA_CHAVE_AQUI
    ```

    Substitua `SUA_CHAVE_AQUI` pela sua chave real da API Gemini.

## Uso

Para iniciar o gerador de histórias, execute o arquivo `main.py`:

```bash
python main.py
```

Siga as instruções no console para interagir com a história.

## Banco de Dados

O projeto utiliza SQLite para persistência de dados. O script `src/database/database_setup.py` cria as tabelas necessárias. Você pode executá-lo manualmente para configurar o banco de dados:

```bash
python src/database/database_setup.py
```

## Contribuição

Contribuições são bem-vindas! Sinta-se à vontade para abrir issues e pull requests.

