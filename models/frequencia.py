# Classe responsável por representar um registro de frequência.
class Frequencia:

    # Construtor com os campos usados no controle de frequência.
    def __init__(
        self,
        aluno,
        curso,
        data_aula,
        presenca,
        observacao,
    ):

        self.aluno = aluno
        self.curso = curso
        self.data_aula = data_aula
        self.presenca = presenca
        self.observacao = observacao