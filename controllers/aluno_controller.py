from datetime import datetime

from database.conexao import conectar


# Função auxiliar para converter datas da interface para o formato do banco.
def converter_data_para_banco(data):
    if not data:
        return None

    texto = str(data).strip()
    if not texto:
        return None

    if "/" in texto:
        return datetime.strptime(texto, "%d/%m/%Y").strftime("%Y-%m-%d")

    return texto


# Função auxiliar para converter datas do banco para o formato exibido na tela.
def converter_data_para_tela(data):
    if data is None:
        return ""

    if hasattr(data, "strftime"):
        return data.strftime("%d/%m/%Y")

    try:
        return datetime.strptime(str(data), "%Y-%m-%d").strftime("%d/%m/%Y")
    except ValueError:
        return str(data)


    # Função para inserir um novo aluno no banco de dados.
def cadastrar_aluno(aluno):
    conexao = conectar()
    cursor = conexao.cursor()

        # Consulta SQL de inserção do cadastro de alunos.
    sql = """
    INSERT INTO alunos (nome, cpf, rg, data_nascimento, telefone, email, endereco, cidade, estado)
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
    """

        # Tupla com os valores enviados ao MySQL.
    valores = (
        aluno.nome,
        aluno.cpf,
        aluno.rg,
        converter_data_para_banco(aluno.data_nascimento),
        aluno.telefone,
        aluno.email,
        aluno.endereco,
        aluno.cidade,
        aluno.estado,
    )

    try:
        cursor.execute(sql, valores)
        conexao.commit()
    finally:
        cursor.close()
        conexao.close()


# Função para listar todos os alunos cadastrados.
def buscar_alunos():
    conexao = conectar()
    cursor = conexao.cursor()

    # Consulta SQL usada para buscar os registros em ordem de ID.
    sql = """
    SELECT id, nome, cpf, rg, data_nascimento, telefone, email, endereco, cidade, estado
    FROM alunos
    ORDER BY id ASC
    """

    try:
        cursor.execute(sql)
        linhas = cursor.fetchall()
        # Lista com os nomes das colunas retornadas pelo banco.
        colunas = [coluna[0] for coluna in cursor.description]

        # Lista de dicionários com os alunos recuperados do banco.
        alunos = []
        for linha in linhas:
            aluno = dict(zip(colunas, linha))
            aluno["data_nascimento"] = converter_data_para_tela(aluno.get("data_nascimento"))
            alunos.append(aluno)

        return alunos
    finally:
        cursor.close()
        conexao.close()


# Função para buscar um aluno específico pelo ID.
def buscar_aluno_por_id(aluno_id):
    conexao = conectar()
    cursor = conexao.cursor()

    # Consulta SQL com filtro direto pelo identificador.
    sql = """
    SELECT id, nome, cpf, rg, data_nascimento, telefone, email, endereco, cidade, estado
    FROM alunos
    WHERE id = %s
    LIMIT 1
    """

    try:
        cursor.execute(sql, (aluno_id,))
        linha = cursor.fetchone()

        if linha is None:
            return None

        # Dicionário montado a partir da linha retornada pelo MySQL.
        colunas = [coluna[0] for coluna in cursor.description]
        aluno = dict(zip(colunas, linha))
        aluno["data_nascimento"] = converter_data_para_tela(aluno.get("data_nascimento"))
        return aluno
    finally:
        cursor.close()
        conexao.close()


# Função para atualizar um aluno já cadastrado.
def atualizar_aluno(aluno_id, aluno):
    conexao = conectar()
    cursor = conexao.cursor()

    # SQL de atualização com o ID no final da tupla de valores.
    sql = """
    UPDATE alunos
    SET nome = %s, cpf = %s, rg = %s, data_nascimento = %s, telefone = %s,
        email = %s, endereco = %s, cidade = %s, estado = %s
    WHERE id = %s
    """

    valores = (
        aluno.nome,
        aluno.cpf,
        aluno.rg,
        converter_data_para_banco(aluno.data_nascimento),
        aluno.telefone,
        aluno.email,
        aluno.endereco,
        aluno.cidade,
        aluno.estado,
        aluno_id,
    )

    try:
        cursor.execute(sql, valores)
        conexao.commit()
    finally:
        cursor.close()
        conexao.close()


# Função para excluir um aluno pelo ID.
def excluir_aluno(aluno_id):
    conexao = conectar()
    cursor = conexao.cursor()

    # Tupla de um único valor usada na exclusão.
    sql = "DELETE FROM alunos WHERE id = %s"

    try:
        cursor.execute(sql, (aluno_id,))
        conexao.commit()
    finally:
        cursor.close()
        conexao.close()