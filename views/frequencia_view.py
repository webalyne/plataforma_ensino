import tkinter as tk

import customtkinter as ctk
from tkinter import messagebox, simpledialog

from controllers.aluno_controller import buscar_alunos
from controllers.curso_controller import buscar_cursos
from controllers.frequencia_controller import (
    atualizar_frequencia,
    buscar_frequencia_por_id,
    buscar_frequencias,
    cadastrar_frequencia,
    excluir_frequencia,
)
from models.frequencia import Frequencia


class FrequenciaView(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master)

        # Variáveis de controle da tela de frequência.
        self.frequencia_selecionada_id = None
        self.campos_formulario = []
        self.linhas_tabela = []

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        self.criar_interface()
        self.carregar_opcoes()
        self.carregar_lista_frequencias()

    # monta toda a tela
    def criar_interface(self):
        # Título principal da tela.
        titulo = ctk.CTkLabel(
            self,
            text="Controle de Frequência",
            font=("Arial", 24, "bold")
        )
        titulo.grid(row=0, column=0, sticky="ew", padx=20, pady=(20, 10))

        # Área superior com formulário e ações.
        self.container_superior = ctk.CTkFrame(self)
        self.container_superior.grid(row=1, column=0, sticky="nsew", padx=20, pady=(0, 10))
        self.container_superior.grid_columnconfigure(0, weight=5)
        self.container_superior.grid_columnconfigure(1, weight=1)

        # Formulário com rolagem vertical.
        self.frame_formulario = ctk.CTkScrollableFrame(self.container_superior, height=320)
        self.frame_formulario.grid(row=0, column=0, sticky="nsew", padx=(15, 10), pady=15)
        self.frame_formulario.grid_columnconfigure(0, weight=1)
        self.frame_formulario.grid_columnconfigure(1, weight=1)

        # Painel lateral com os botões.
        self.frame_acoes = ctk.CTkFrame(self.container_superior)
        self.frame_acoes.grid(row=0, column=1, sticky="ns", padx=(10, 15), pady=15)
        self.frame_acoes.configure(width=180)

        self.criar_formulario()
        self.criar_botoes_acao()

        # Área inferior com a listagem.
        self.container_lista = ctk.CTkFrame(self)
        self.container_lista.grid(row=2, column=0, sticky="nsew", padx=20, pady=(0, 20))
        self.container_lista.grid_columnconfigure(0, weight=1)
        self.container_lista.grid_rowconfigure(2, weight=1)

        titulo_lista = ctk.CTkLabel(self.container_lista, text="Lista de Frequências", font=("Arial", 18, "bold"))
        titulo_lista.grid(row=0, column=0, sticky="w", padx=15, pady=(15, 5))

        self.criar_cabecalho_tabela()

        self.quadro_tabela = ctk.CTkFrame(self.container_lista)
        self.quadro_tabela.grid(row=2, column=0, sticky="nsew", padx=15, pady=(0, 15))
        self.quadro_tabela.grid_rowconfigure(0, weight=1)
        self.quadro_tabela.grid_columnconfigure(0, weight=1)

        self.canvas_tabela = tk.Canvas(self.quadro_tabela, highlightthickness=0, bg="#2b2b2b")
        self.scroll_y = tk.Scrollbar(self.quadro_tabela, orient="vertical", command=self.canvas_tabela.yview)
        self.scroll_x = tk.Scrollbar(self.quadro_tabela, orient="horizontal", command=self.canvas_tabela.xview)
        self.canvas_tabela.configure(yscrollcommand=self.scroll_y.set, xscrollcommand=self.scroll_x.set)

        self.canvas_tabela.grid(row=0, column=0, sticky="nsew")
        self.scroll_y.grid(row=0, column=1, sticky="ns")
        self.scroll_x.grid(row=1, column=0, sticky="ew")

        self.area_tabela = ctk.CTkFrame(self.canvas_tabela)
        self.area_tabela_id = self.canvas_tabela.create_window((0, 0), window=self.area_tabela, anchor="nw")

        self.area_tabela.bind("<Configure>", self.ajustar_scroll)
        self.canvas_tabela.bind("<Configure>", self.ajustar_largura)

    # carrega alunos e cursos para os combos
    def carregar_opcoes(self):
        # Listas preenchidas com dados dos alunos e cursos.
        alunos = buscar_alunos()
        cursos = buscar_cursos()

        self.alunos_opcoes = [aluno.get("nome", "") for aluno in alunos]
        self.cursos_opcoes = [curso.get("nome", "") for curso in cursos]

        self.combo_aluno.configure(values=self.alunos_opcoes)
        self.combo_curso.configure(values=self.cursos_opcoes)

    # cria os campos do formulário
    def criar_formulario(self):
        # Lista de campos usada para montar o formulário.
        campos = [
            ("Aluno", "aluno"),
            ("Curso", "curso"),
            ("Data da Aula", "data_aula"),
            ("Presença", "presenca"),
            ("Observação", "observacao"),
        ]

        self.entradas = {}

        for indice, (rotulo, chave) in enumerate(campos):
            linha = (indice // 2) * 2
            coluna = indice % 2

            label = ctk.CTkLabel(self.frame_formulario, text=rotulo)
            label.grid(row=linha, column=coluna, sticky="w", padx=10, pady=(8, 2))

            if chave == "aluno":
                entrada = ctk.CTkComboBox(self.frame_formulario, values=[])
                self.combo_aluno = entrada
            elif chave == "curso":
                entrada = ctk.CTkComboBox(self.frame_formulario, values=[])
                self.combo_curso = entrada
            elif chave == "presenca":
                entrada = ctk.CTkComboBox(self.frame_formulario, values=["Presente", "Ausente"])
            elif chave == "observacao":
                entrada = ctk.CTkTextbox(self.frame_formulario, height=90)
            else:
                entrada = ctk.CTkEntry(self.frame_formulario, width=420)

            entrada.grid(row=linha + 1, column=coluna, sticky="ew", padx=10, pady=(0, 8))
            self.entradas[chave] = entrada
            self.campos_formulario.append((chave, label, entrada))

        # Lista explícita com os widgets criados no formulário.
        self.widgets_formulario = [entrada for _, entrada in self.entradas.items()]

        self.combo_aluno.set("Escolha um aluno")
        self.combo_curso.set("Escolha um curso")
        self.entradas["presenca"].set("Presente")

    # cria os botões de ação
    def criar_botoes_acao(self):
        # Botões de ação da entidade frequência.
        largura_botao = 180
        altura_botao = 40

        titulo = ctk.CTkLabel(self.frame_acoes, text="Ações", font=("Arial", 18, "bold"))
        titulo.pack(padx=15, pady=(15, 10))

        self.botao_salvar = ctk.CTkButton(self.frame_acoes, text="Salvar", width=largura_botao, height=altura_botao, command=self.salvar_frequencia)
        self.botao_salvar.pack(fill="x", padx=15, pady=6)

        self.botao_consultar = ctk.CTkButton(self.frame_acoes, text="Consultar", width=largura_botao, height=altura_botao, command=self.consultar_frequencia)
        self.botao_consultar.pack(fill="x", padx=15, pady=6)

        self.botao_atualizar = ctk.CTkButton(self.frame_acoes, text="Atualizar", width=largura_botao, height=altura_botao, command=self.atualizar_frequencia)
        self.botao_atualizar.pack(fill="x", padx=15, pady=6)

        self.botao_limpar = ctk.CTkButton(self.frame_acoes, text="Limpar", width=largura_botao, height=altura_botao, command=self.limpar_formulario)
        self.botao_limpar.pack(fill="x", padx=15, pady=6)

        self.botao_excluir = ctk.CTkButton(
            self.frame_acoes,
            text="Excluir",
            width=largura_botao,
            height=altura_botao,
            fg_color="#b03a2e",
            hover_color="#922b21",
            command=self.excluir_frequencia,
        )
        self.botao_excluir.pack(fill="x", padx=15, pady=6)

        # Lista organizada dos botões da lateral.
        self.botoes_acao = [
            self.botao_salvar,
            self.botao_consultar,
            self.botao_atualizar,
            self.botao_limpar,
            self.botao_excluir,
        ]

        self.etiqueta_selecao = ctk.CTkLabel(self.frame_acoes, text="Nenhuma frequência selecionada", wraplength=180)
        self.etiqueta_selecao.pack(fill="x", padx=15, pady=(18, 15))

    # cabeçalho da tabela
    def criar_cabecalho_tabela(self):
        # Cabeçalho da tabela com colunas definidas manualmente.
        cabecalho = ctk.CTkFrame(self.container_lista)
        cabecalho.grid(row=1, column=0, sticky="ew", padx=15, pady=(0, 5))

        self.colunas_tabela = [
            ("ID", 50),
            ("Aluno", 170),
            ("Curso", 170),
            ("Data da Aula", 120),
            ("Presença", 100),
            ("Observação", 220),
        ]

        for indice, (coluna, largura) in enumerate(self.colunas_tabela):
            label = ctk.CTkLabel(cabecalho, text=coluna, font=("Arial", 13, "bold"), width=largura)
            label.grid(row=0, column=indice, sticky="ew", padx=4, pady=8)

    # ajusta o scroll vertical da tabela
    def ajustar_scroll(self, event):
        self.canvas_tabela.configure(scrollregion=self.canvas_tabela.bbox("all"))

    def ajustar_largura(self, event):
        self.canvas_tabela.itemconfigure(self.area_tabela_id, width=event.width)

    # pega os dados do formulário e monta um objeto Frequencia
    def pegar_dados_do_formulario(self):
        # Dicionário com os dados do formulário antes de montar o modelo.
        dados_frequencia = {
            "aluno": self.entradas["aluno"].get(),
            "curso": self.entradas["curso"].get(),
            "data_aula": self.entradas["data_aula"].get(),
            "presenca": self.entradas["presenca"].get(),
            "observacao": self.entradas["observacao"].get("1.0", "end").strip(),
        }

        return Frequencia(**dados_frequencia)

    # salva uma nova frequência
    def salvar_frequencia(self):
        # Cria o objeto frequência a partir do formulário.
        frequencia = self.pegar_dados_do_formulario()

        try:
            cadastrar_frequencia(frequencia)
        except Exception as erro:
            messagebox.showerror("Erro", f"Falha ao cadastrar frequência: {erro}")
            return

        messagebox.showinfo("Sucesso", "Frequência cadastrada com sucesso!")
        self.limpar_formulario()
        self.carregar_lista_frequencias()

    # atualiza a frequência selecionada
    def atualizar_frequencia(self):
        if self.frequencia_selecionada_id is None:
            messagebox.showwarning("Atenção", "Selecione uma frequência na lista para editar.")
            return

        # Reaproveita os campos preenchidos para atualizar o registro.
        frequencia = self.pegar_dados_do_formulario()

        try:
            atualizar_frequencia(self.frequencia_selecionada_id, frequencia)
        except Exception as erro:
            messagebox.showerror("Erro", f"Falha ao atualizar frequência: {erro}")
            return

        messagebox.showinfo("Sucesso", "Frequência atualizada com sucesso!")
        self.limpar_formulario()
        self.carregar_lista_frequencias()

    # exclui a frequência selecionada
    def excluir_frequencia(self):
        if self.frequencia_selecionada_id is None:
            messagebox.showwarning("Atenção", "Selecione uma frequência na lista para excluir.")
            return

        confirmar = messagebox.askyesno("Confirmar", "Deseja realmente excluir esta frequência?")
        if not confirmar:
            return

        try:
            excluir_frequencia(self.frequencia_selecionada_id)
        except Exception as erro:
            messagebox.showerror("Erro", f"Falha ao excluir frequência: {erro}")
            return

        messagebox.showinfo("Sucesso", "Frequência excluída com sucesso!")
        self.limpar_formulario()
        self.carregar_lista_frequencias()

    def consultar_frequencia(self):
        # Consulta por ID digitado pelo usuário.
        texto_id = simpledialog.askstring("Consultar frequência", "Digite o ID da frequência:", parent=self)

        if texto_id is None:
            return

        texto_id = texto_id.strip()
        if not texto_id.isdigit():
            messagebox.showwarning("Atenção", "Digite um ID válido.")
            return

        frequencia = buscar_frequencia_por_id(int(texto_id))
        if frequencia is None:
            messagebox.showinfo("Consulta", "Frequência não encontrada.")
            return

        self.selecionar_frequencia(frequencia)
        self.carregar_lista_frequencias()

    # preenche o formulário com o item selecionado
    def selecionar_frequencia(self, frequencia):
        # Guarda o ID da frequência selecionada.
        self.frequencia_selecionada_id = frequencia["id"]

        self.entradas["aluno"].set(frequencia.get("aluno", "Escolha um aluno"))
        self.entradas["curso"].set(frequencia.get("curso", "Escolha um curso"))
        self.entradas["data_aula"].delete(0, "end")
        self.entradas["data_aula"].insert(0, frequencia.get("data_aula", ""))
        self.entradas["presenca"].set(frequencia.get("presenca", "Presente"))
        self.entradas["observacao"].delete("1.0", "end")
        self.entradas["observacao"].insert("1.0", frequencia.get("observacao", ""))

        self.etiqueta_selecao.configure(text=f"Selecionado: {frequencia.get('id')} - {frequencia.get('aluno', '')}")

    # limpa os campos do formulário
    def limpar_formulario(self):
        self.frequencia_selecionada_id = None
        self.etiqueta_selecao.configure(text="Nenhuma frequência selecionada")

        # Lista de widgets usada para limpar o formulário.
        self.entradas["aluno"].set("Escolha um aluno")
        self.entradas["curso"].set("Escolha um curso")
        self.entradas["data_aula"].delete(0, "end")
        self.entradas["presenca"].set("Presente")
        self.entradas["observacao"].delete("1.0", "end")

    # limpa as linhas antigas da tabela
    def limpar_linhas_tabela(self):
        for widget in self.linhas_tabela:
            widget.destroy()
        self.linhas_tabela = []

    # carrega as frequências do banco e monta a tabela
    def carregar_lista_frequencias(self):
        # Lista de frequências retornada do banco.
        frequencias = buscar_frequencias()
        self.limpar_linhas_tabela()

        if not frequencias:
            vazio = ctk.CTkLabel(self.area_tabela, text="Nenhuma frequência cadastrada ainda.")
            vazio.grid(row=0, column=0, sticky="w", padx=10, pady=10)
            self.linhas_tabela.append(vazio)
            return

        for indice, frequencia in enumerate(frequencias):
            if frequencia.get("id") == self.frequencia_selecionada_id:
                cor_fundo = "#3a3a3a"
            elif indice % 2 == 0:
                cor_fundo = "#2f2f2f"
            else:
                cor_fundo = "#262626"

            linha = ctk.CTkFrame(self.area_tabela, fg_color=cor_fundo, corner_radius=8)
            linha.grid(row=indice, column=0, sticky="ew", padx=5, pady=4)

            for coluna_indice, (_, largura) in enumerate(self.colunas_tabela):
                linha.grid_columnconfigure(coluna_indice, weight=0, minsize=largura)

            # Lista com os valores que serão exibidos na linha.
            valores = [
                frequencia.get("id", ""),
                frequencia.get("aluno", ""),
                frequencia.get("curso", ""),
                frequencia.get("data_aula", ""),
                frequencia.get("presenca", ""),
                frequencia.get("observacao", ""),
            ]

            for coluna, valor in enumerate(valores):
                label = ctk.CTkLabel(linha, text=str(valor), anchor="w", width=self.colunas_tabela[coluna][1])
                label.grid(row=0, column=coluna, sticky="ew", padx=6, pady=8)
                label.bind("<Button-1>", lambda evento, registro=frequencia: self.selecionar_frequencia(registro))

            linha.bind("<Button-1>", lambda evento, registro=frequencia: self.selecionar_frequencia(registro))
            self.linhas_tabela.append(linha)