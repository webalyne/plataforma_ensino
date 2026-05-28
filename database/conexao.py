import os
import mysql.connector


def conectar():
    # Função central responsável por abrir a conexão com o MySQL.
    host = os.environ.get("DB_HOST", "localhost")
    user = os.environ.get("DB_USER", "root")
    password = os.environ.get("DB_PASSWORD", "")
    database = os.environ.get("DB_NAME", "plataforma_ensino")

    try:
        # Parâmetros enviados ao conector em formato de dicionário nomeado.
        conexao = mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            database=database,
        )
        return conexao
    except mysql.connector.Error:
        raise