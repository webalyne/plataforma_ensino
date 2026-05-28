# Classe responsável por representar um curso cadastrado.
class Curso:

    # Construtor com os dados principais do curso.
    def __init__(
        self,
        nome,
        descricao,
        carga_horaria,
        professor,
        sala,
        turno,
        duracao,
        categoria,
        status,
    ):

        self.nome = nome
        self.descricao = descricao
        self.carga_horaria = carga_horaria
        self.professor = professor
        self.sala = sala
        self.turno = turno
        self.duracao = duracao
        self.categoria = categoria
        self.status = status