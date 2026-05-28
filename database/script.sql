CREATE DATABASE plataforma_ensino;

CREATE TABLE alunos (
    id INT PRIMARY KEY AUTO_INCREMENT,
    nome VARCHAR(100),
    cpf VARCHAR(14),
    rg VARCHAR(20),
    data_nascimento DATE,
    telefone VARCHAR(20),
    email VARCHAR(100),
    endereco VARCHAR(150),
    cidade VARCHAR(100),
    estado VARCHAR(50)
);

CREATE TABLE professores (
    id INT PRIMARY KEY AUTO_INCREMENT,
    nome VARCHAR(100),
    cpf VARCHAR(14),
    especialidade VARCHAR(100),
    telefone VARCHAR(20),
    email VARCHAR(100),
    formacao VARCHAR(100),
    salario DECIMAL(10,2),
    endereco VARCHAR(150),
    cidade VARCHAR(100)
);

CREATE TABLE cursos (
    id INT PRIMARY KEY AUTO_INCREMENT,
    nome VARCHAR(100),
    descricao TEXT,
    carga_horaria INT,
    professor VARCHAR(100),
    sala VARCHAR(50),
    turno VARCHAR(50),
    duracao VARCHAR(50),
    categoria VARCHAR(100),
    status VARCHAR(50)
);

CREATE TABLE frequencia (
    id INT PRIMARY KEY AUTO_INCREMENT,
    aluno VARCHAR(100),
    curso VARCHAR(100),
    data_aula DATE,
    presenca VARCHAR(10),
    observacao TEXT
);