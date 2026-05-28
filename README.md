# Plataforma de Ensino

Sistema desktop de gestão acadêmica desenvolvido em Python com interface gráfica usando CustomTkinter.

## Visão geral

A aplicação oferece um menu principal para gerenciar:

- Alunos
- Professores
- Cursos
- Frequência

O projeto organiza a lógica em camadas:

- `controllers/` - lógica de controle e fluxo entre UI e dados
- `models/` - classes de domínio para aluno, professor, curso e frequência
- `views/` - telas da interface gráfica
- `database/` - conexão com o banco de dados e scripts de inicialização
- `assets/` - recursos visuais, como o logo

## Requisitos

- Python 3.10 ou superior
- MySQL Server rodando localmente ou em um servidor acessível
- Pacotes Python:
  - `customtkinter`
  - `mysql-connector-python`

## Configuração

1. Instale as dependências:

```bash
pip install customtkinter mysql-connector-python
```

2. Configure as variáveis de ambiente do banco de dados, se necessário:

- `DB_HOST` (padrão: `localhost`)
- `DB_USER` (padrão: `root`)
- `DB_PASSWORD` (padrão: vazio)
- `DB_NAME` (padrão: `plataforma_ensino`)

3. Crie o banco de dados MySQL e execute o script de inicialização se houver:

```bash
# Exemplo usando mysql client
mysql -u root -p plataforma_ensino < database/script.sql
```

## Como executar

No diretório do projeto, execute:

```bash
python main.py
```

## Estrutura do projeto

- `main.py` - ponto de entrada da aplicação
- `controllers/` - controle das operações
- `models/` - modelos de dados
- `views/` - interface gráfica
- `database/` - conexão com MySQL e scripts SQL
- `assets/` - imagens e recursos do sistema

## Observações

Este projeto atualmente utiliza MySQL para persistência de dados.
A interface é construída com `customtkinter`, que depende de `tkinter` instalado com Python.
