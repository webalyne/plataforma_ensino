# Classe responsável por representar um professor na aplicação.
class Professor:

    # Construtor com os dados usados no CRUD de professores.
    def __init__(
        self,
        nome,
        cpf,
        especialidade,
        telefone,
        email,
        formacao,
        salario,
        endereco,
        cidade,
    ):

        self.nome = nome
        self.cpf = cpf
        self.especialidade = especialidade
        self.telefone = telefone
        self.email = email
        self.formacao = formacao
        self.salario = salario
        self.endereco = endereco
        self.cidade = cidade