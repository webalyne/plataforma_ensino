# Classe responsável por representar um aluno na aplicação.
class Aluno:

    # Construtor com os dados básicos do cadastro de alunos.
    def __init__(
        self,
        nome,
        cpf,
        rg,
        data_nascimento,
        telefone,
        email,
        endereco,
        cidade,
        estado
    ):

        self.nome = nome
        self.cpf = cpf
        self.rg = rg
        self.data_nascimento = data_nascimento
        self.telefone = telefone
        self.email = email
        self.endereco = endereco
        self.cidade = cidade
        self.estado = estado