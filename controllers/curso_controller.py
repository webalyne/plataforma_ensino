from database.conexao import conectar


# Função auxiliar para converter a carga horária da tela para inteiro.
def converter_carga_horaria_para_banco(carga_horaria):
    if carga_horaria is None:
        return None

    texto = str(carga_horaria).strip()
    if not texto:
        return None

    try:
        return int(texto)
    except ValueError:
        return None


# Função para inserir um novo curso no banco de dados.
def cadastrar_curso(curso):
    conexao = conectar()
    cursor = conexao.cursor()

    # Consulta SQL de inserção do cadastro de cursos.
    sql = """
    INSERT INTO cursos (
        nome,
        descricao,
        carga_horaria,
        professor,
        sala,
        turno,
        duracao,
        categoria,
        status
    )
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
    """

    # Tupla com os valores enviados ao MySQL.
    valores = (
        curso.nome,
        curso.descricao,
        converter_carga_horaria_para_banco(curso.carga_horaria),
        curso.professor,
        curso.sala,
        curso.turno,
        curso.duracao,
        curso.categoria,
        curso.status,
    )

    try:
        cursor.execute(sql, valores)
        conexao.commit()
    finally:
        cursor.close()
        conexao.close()


# Função para listar todos os cursos cadastrados.
def buscar_cursos():
    conexao = conectar()
    cursor = conexao.cursor()

    # Consulta SQL usada para recuperar os cursos em ordem de ID.
    sql = """
    SELECT id, nome, descricao, carga_horaria, professor, sala, turno, duracao, categoria, status
    FROM cursos
    ORDER BY id ASC
    """

    try:
        cursor.execute(sql)
        linhas = cursor.fetchall()
        # Lista com os nomes das colunas retornadas pelo cursor.
        colunas = [coluna[0] for coluna in cursor.description]

        # Lista de dicionários com os cursos recuperados do banco.
        cursos = []
        for linha in linhas:
            curso = dict(zip(colunas, linha))
            cursos.append(curso)

        return cursos
    finally:
        cursor.close()
        conexao.close()


# Função para buscar um curso específico pelo ID.
def buscar_curso_por_id(curso_id):
    conexao = conectar()
    cursor = conexao.cursor()

    # Consulta SQL com filtro direto pelo identificador.
    sql = """
    SELECT id, nome, descricao, carga_horaria, professor, sala, turno, duracao, categoria, status
    FROM cursos
    WHERE id = %s
    LIMIT 1
    """

    try:
        cursor.execute(sql, (curso_id,))
        linha = cursor.fetchone()

        if linha is None:
            return None

        # Dicionário montado a partir da linha retornada pelo banco.
        colunas = [coluna[0] for coluna in cursor.description]
        return dict(zip(colunas, linha))
    finally:
        cursor.close()
        conexao.close()


# Função para atualizar um curso pelo ID.
def atualizar_curso(curso_id, curso):
    conexao = conectar()
    cursor = conexao.cursor()

    # SQL de atualização com o ID no final da tupla de valores.
    sql = """
    UPDATE cursos
    SET nome = %s,
        descricao = %s,
        carga_horaria = %s,
        professor = %s,
        sala = %s,
        turno = %s,
        duracao = %s,
        categoria = %s,
        status = %s
    WHERE id = %s
    """

    valores = (
        curso.nome,
        curso.descricao,
        converter_carga_horaria_para_banco(curso.carga_horaria),
        curso.professor,
        curso.sala,
        curso.turno,
        curso.duracao,
        curso.categoria,
        curso.status,
        curso_id,
    )

    try:
        cursor.execute(sql, valores)
        conexao.commit()
    finally:
        cursor.close()
        conexao.close()


# Função para excluir um curso pelo ID.
def excluir_curso(curso_id):
    conexao = conectar()
    cursor = conexao.cursor()

    # Tupla de um único valor usada na exclusão.
    sql = "DELETE FROM cursos WHERE id = %s"

    try:
        cursor.execute(sql, (curso_id,))
        conexao.commit()
    finally:
        cursor.close()
        conexao.close()