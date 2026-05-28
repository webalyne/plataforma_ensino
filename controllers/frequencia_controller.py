from datetime import datetime

from database.conexao import conectar


# Função auxiliar para converter a data da tela para o formato do MySQL.
def converter_data_para_banco(data_aula):
    if not data_aula:
        return None

    texto = str(data_aula).strip()
    if not texto:
        return None

    if "/" in texto:
        return datetime.strptime(texto, "%d/%m/%Y").strftime("%Y-%m-%d")

    return texto


# Função auxiliar para converter a data do banco para exibição na tela.
def converter_data_para_tela(data_aula):
    if data_aula is None:
        return ""

    if hasattr(data_aula, "strftime"):
        return data_aula.strftime("%d/%m/%Y")

    try:
        return datetime.strptime(str(data_aula), "%Y-%m-%d").strftime("%d/%m/%Y")
    except ValueError:
        return str(data_aula)


# Função para inserir uma nova frequência no banco de dados.
def cadastrar_frequencia(frequencia):
    conexao = conectar()
    cursor = conexao.cursor()

    # Consulta SQL de inserção do controle de frequência.
    sql = """
    INSERT INTO frequencia (
        aluno,
        curso,
        data_aula,
        presenca,
        observacao
    )
    VALUES (%s, %s, %s, %s, %s)
    """

    # Tupla com os valores enviados ao MySQL.
    valores = (
        frequencia.aluno,
        frequencia.curso,
        converter_data_para_banco(frequencia.data_aula),
        frequencia.presenca,
        frequencia.observacao,
    )

    try:
        cursor.execute(sql, valores)
        conexao.commit()
    finally:
        cursor.close()
        conexao.close()


# Função para listar todas as frequências cadastradas.
def buscar_frequencias():
    conexao = conectar()
    cursor = conexao.cursor()

    # Consulta SQL usada para recuperar os registros de frequência.
    sql = """
    SELECT id, aluno, curso, data_aula, presenca, observacao
    FROM frequencia
    ORDER BY id ASC
    """

    try:
        cursor.execute(sql)
        linhas = cursor.fetchall()
        # Lista com os nomes das colunas retornadas pelo cursor.
        colunas = [coluna[0] for coluna in cursor.description]

        # Lista de dicionários com as frequências recuperadas do banco.
        frequencias = []
        for linha in linhas:
            frequencia = dict(zip(colunas, linha))
            frequencia["data_aula"] = converter_data_para_tela(frequencia.get("data_aula"))
            frequencias.append(frequencia)

        return frequencias
    finally:
        cursor.close()
        conexao.close()


# Função para buscar uma frequência específica pelo ID.
def buscar_frequencia_por_id(frequencia_id):
    conexao = conectar()
    cursor = conexao.cursor()

    # Consulta SQL com filtro direto pelo identificador.
    sql = """
    SELECT id, aluno, curso, data_aula, presenca, observacao
    FROM frequencia
    WHERE id = %s
    LIMIT 1
    """

    try:
        cursor.execute(sql, (frequencia_id,))
        linha = cursor.fetchone()

        if linha is None:
            return None

        # Dicionário montado a partir da linha retornada pelo banco.
        colunas = [coluna[0] for coluna in cursor.description]
        frequencia = dict(zip(colunas, linha))
        frequencia["data_aula"] = converter_data_para_tela(frequencia.get("data_aula"))
        return frequencia
    finally:
        cursor.close()
        conexao.close()


# Função para atualizar uma frequência pelo ID.
def atualizar_frequencia(frequencia_id, frequencia):
    conexao = conectar()
    cursor = conexao.cursor()

    # SQL de atualização com o ID no final da tupla de valores.
    sql = """
    UPDATE frequencia
    SET aluno = %s,
        curso = %s,
        data_aula = %s,
        presenca = %s,
        observacao = %s
    WHERE id = %s
    """

    valores = (
        frequencia.aluno,
        frequencia.curso,
        converter_data_para_banco(frequencia.data_aula),
        frequencia.presenca,
        frequencia.observacao,
        frequencia_id,
    )

    try:
        cursor.execute(sql, valores)
        conexao.commit()
    finally:
        cursor.close()
        conexao.close()


# Função para excluir uma frequência pelo ID.
def excluir_frequencia(frequencia_id):
    conexao = conectar()
    cursor = conexao.cursor()

    # Tupla de um único valor usada na exclusão.
    sql = "DELETE FROM frequencia WHERE id = %s"

    try:
        cursor.execute(sql, (frequencia_id,))
        conexao.commit()
    finally:
        cursor.close()
        conexao.close()