from pathlib import Path

import customtkinter as ctk
import tkinter as tk

from views.aluno_view import AlunoView
from views.professor_view import ProfessorView
from views.curso_view import CursoView
from views.frequencia_view import FrequenciaView


class MenuPrincipal(ctk.CTk):

    def __init__(self):
        super().__init__()

        # Configuração da janela principal do sistema.
        self.title("Plataforma de Ensino")
        self.geometry("1200x700")

        # Caminho do logo organizado no pacote de recursos.
        caminho_logo = Path(__file__).resolve().parent.parent / "assets" / "logo" / "image.png"
        # A imagem original é grande; a subamostragem deixa o logo mais harmonioso.
        self.logo_imagem = tk.PhotoImage(file=str(caminho_logo)).subsample(6, 6)

        # Cabeçalho com logo e título do sistema.
        cabecalho = ctk.CTkFrame(self, fg_color="transparent")
        cabecalho.pack(pady=14)

        logo = ctk.CTkLabel(cabecalho, text="", image=self.logo_imagem)
        logo.pack(side="left", padx=(0, 10))

        titulo = ctk.CTkLabel(cabecalho, text="Sistema Plataforma de Ensino", font=("Arial", 28, "bold"))
        titulo.pack(side="left")

        # Área principal que reúne menu lateral e conteúdo.
        self.frame_principal = ctk.CTkFrame(self)
        self.frame_principal.pack(fill="both", expand=True, padx=20, pady=20)

        # Menu lateral com os botões das entidades.
        self.menu_lateral = ctk.CTkFrame(
            self.frame_principal,
            width=250
        )

        self.menu_lateral.pack(side="left", fill="y", padx=10, pady=10)

        # Área de conteúdo onde as telas são abertas.
        self.area_conteudo = ctk.CTkFrame(self.frame_principal)

        self.area_conteudo.pack(
            side="right",
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        # Botões do menu principal.
        self.criar_botoes_menu()

    def criar_botoes_menu(self):
        # Lista com os botões principais da navegação.
        botoes_menu = [
            ("Alunos", self.abrir_tela_alunos),
            ("Professores", self.abrir_tela_professores),
            ("Cursos", self.abrir_tela_cursos),
            ("Frequência", self.abrir_tela_frequencia),
        ]

        self.botoes_menu = []

        for texto, comando in botoes_menu:
            botao = ctk.CTkButton(
                self.menu_lateral,
                text=texto,
                width=200,
                height=40,
                command=comando,
            )
            botao.pack(pady=10)
            self.botoes_menu.append(botao)

        botao_sair = ctk.CTkButton(
            self.menu_lateral,
            text="Sair",
            width=200,
            height=40,
            command=self.destroy
        )

        botao_sair.pack(pady=40)
        self.botoes_menu.append(botao_sair)
        
    def abrir_tela_alunos(self):

        # Limpa o conteúdo anterior antes de abrir a nova tela.
        for widget in self.area_conteudo.winfo_children():
            widget.destroy()

        # Abre a tela de alunos na área central.
        tela = AlunoView(self.area_conteudo)

        tela.pack(
            fill="both",
            expand=True
        )

    def abrir_tela_professores(self):

        # Limpa o conteúdo anterior antes de abrir a nova tela.
        for widget in self.area_conteudo.winfo_children():
            widget.destroy()

        # Abre a tela de professores na área central.
        tela = ProfessorView(self.area_conteudo)

        tela.pack(
            fill="both",
            expand=True
        )

    def abrir_tela_cursos(self):

        # Limpa o conteúdo anterior antes de abrir a nova tela.
        for widget in self.area_conteudo.winfo_children():
            widget.destroy()

        # Abre a tela de cursos na área central.
        tela = CursoView(self.area_conteudo)

        tela.pack(
            fill="both",
            expand=True
        )

    def abrir_tela_frequencia(self):

        # Limpa o conteúdo anterior antes de abrir a nova tela.
        for widget in self.area_conteudo.winfo_children():
            widget.destroy()

        # Abre a tela de frequência na área central.
        tela = FrequenciaView(self.area_conteudo)

        tela.pack(
            fill="both",
            expand=True
        )