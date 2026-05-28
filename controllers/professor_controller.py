from decimal import Decimal, InvalidOperation

from database.conexao import conectar


# Função auxiliar para converter o salário da tela para o formato do MySQL.
def converter_salario_para_banco(salario):
    if salario is None:
        return None

    texto = str(salario).strip()
    if not texto:
        return None

    texto = texto.replace(".", "").replace(",", ".")

    try:
        return Decimal(texto)
    except InvalidOperation:
        return None


# Função auxiliar para formatar o salário para exibição na tela.
def converter_salario_para_tela(valor):
    if valor is None:
        return ""

    try:
        return f"{float(valor):.2f}".replace(".", ",")
    except (TypeError, ValueError):
        return str(valor)


# Função para inserir um novo professor no banco de dados.
def cadastrar_professor(professor):
    conexao = conectar()
    cursor = conexao.cursor()

    # Consulta SQL de inserção do cadastro de professores.
    sql = """
    INSERT INTO professores (
        nome,
        cpf,
        especialidade,
        telefone,
        email,
        formacao,
        salario,
        endereco,
        cidade
    )
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
    """

    # Tupla com os valores enviados ao MySQL.
    valores = (
        professor.nome,
        professor.cpf,
        professor.especialidade,
        professor.telefone,
        professor.email,
        professor.formacao,
        converter_salario_para_banco(professor.salario),
        professor.endereco,
        professor.cidade,
    )

    try:
        cursor.execute(sql, valores)
        conexao.commit()
    finally:
        cursor.close()
        conexao.close()


# Função para listar todos os professores cadastrados.
def buscar_professores():
    conexao = conectar()
    cursor = conexao.cursor()

    # Consulta SQL usada para recuperar os professores em ordem de ID.
    sql = """
    SELECT id, nome, cpf, especialidade, telefone, email, formacao, salario, endereco, cidade
    FROM professores
    ORDER BY id ASC
    """

    try:
        cursor.execute(sql)
        linhas = cursor.fetchall()
        # Lista com os nomes das colunas retornadas pelo cursor.
        colunas = [coluna[0] for coluna in cursor.description]

        # Lista de dicionários com os professores retornados do banco.
        professores = []
        for linha in linhas:
            professor = dict(zip(colunas, linha))
            professor["salario"] = converter_salario_para_tela(professor.get("salario"))
            professores.append(professor)

        return professores
    finally:
        cursor.close()
        conexao.close()


def buscar_professor_por_id(professor_id):
    conexao = conectar()
    cursor = conexao.cursor()

    sql = """
    SELECT id, nome, cpf, especialidade, telefone, email, formacao, salario, endereco, cidade
    FROM professores
    WHERE id = %s
    LIMIT 1
    """

    try:
        cursor.execute(sql, (professor_id,))
        linha = cursor.fetchone()

        if linha is None:
            return None

        # Dicionário com os dados do professor encontrado.
        colunas = [coluna[0] for coluna in cursor.description]
        professor = dict(zip(colunas, linha))
        professor["salario"] = converter_salario_para_tela(professor.get("salario"))
        return professor
    finally:
        cursor.close()
        conexao.close()


# Função para atualizar um professor pelo ID.
def atualizar_professor(professor_id, professor):
    conexao = conectar()
    cursor = conexao.cursor()

    # SQL de atualização com o ID no final da tupla de valores.
    sql = """
    UPDATE professores
    SET nome = %s,
        cpf = %s,
        especialidade = %s,
        telefone = %s,
        email = %s,
        formacao = %s,
        salario = %s,
        endereco = %s,
        cidade = %s
    WHERE id = %s
    """

    valores = (
        professor.nome,
        professor.cpf,
        professor.especialidade,
        professor.telefone,
        professor.email,
        professor.formacao,
        converter_salario_para_banco(professor.salario),
        professor.endereco,
        professor.cidade,
        professor_id,
    )

    try:
        cursor.execute(sql, valores)
        conexao.commit()
    finally:
        cursor.close()
        conexao.close()


# Função para excluir um professor pelo ID.
def excluir_professor(professor_id):
    conexao = conectar()
    cursor = conexao.cursor()

    # Tupla de um único valor usada na exclusão.
    sql = "DELETE FROM professores WHERE id = %s"

    try:
        cursor.execute(sql, (professor_id,))
        conexao.commit()
    finally:
        cursor.close()
        conexao.close()