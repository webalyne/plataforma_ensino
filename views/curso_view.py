import tkinter as tk

import customtkinter as ctk
from tkinter import messagebox, simpledialog

from controllers.curso_controller import (
    atualizar_curso,
    buscar_curso_por_id,
    buscar_cursos,
    cadastrar_curso,
    excluir_curso,
)
from models.curso import Curso


class CursoView(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master)

        # Variáveis de controle da tela de cursos.
        self.curso_selecionado_id = None
        self.campos_formulario = []
        self.linhas_tabela = []

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        self.criar_interface()
        self.carregar_lista_cursos()

    # monta toda a tela
    def criar_interface(self):
        # Título principal da tela.
        titulo = ctk.CTkLabel(
            self,
            text="Cadastro de Cursos",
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

        titulo_lista = ctk.CTkLabel(self.container_lista, text="Lista de Cursos", font=("Arial", 18, "bold"))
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

    # cria os campos do formulário
    def criar_formulario(self):
        # Lista de campos usada para montar o formulário.
        campos = [
            ("Nome do curso", "nome"),
            ("Descrição", "descricao"),
            ("Carga Horária", "carga_horaria"),
            ("Professor", "professor"),
            ("Sala", "sala"),
            ("Turno", "turno"),
            ("Duração", "duracao"),
            ("Categoria", "categoria"),
            ("Status", "status"),
        ]

        self.entradas = {}

        for indice, (rotulo, chave) in enumerate(campos):
            linha = (indice // 2) * 2
            coluna = indice % 2

            label = ctk.CTkLabel(self.frame_formulario, text=rotulo)
            label.grid(row=linha, column=coluna, sticky="w", padx=10, pady=(8, 2))

            if chave == "descricao":
                entrada = ctk.CTkTextbox(self.frame_formulario, height=90)
            else:
                entrada = ctk.CTkEntry(self.frame_formulario, width=420)

            entrada.grid(row=linha + 1, column=coluna, sticky="ew", padx=10, pady=(0, 8))

            self.entradas[chave] = entrada
            self.campos_formulario.append((chave, label, entrada))

        # Lista explícita com os widgets criados no formulário.
        self.widgets_formulario = [entrada for _, entrada in self.entradas.items()]

    # cria os botões de ação
    def criar_botoes_acao(self):
        # Botões de ação da entidade curso.
        largura_botao = 180
        altura_botao = 40

        titulo = ctk.CTkLabel(self.frame_acoes, text="Ações", font=("Arial", 18, "bold"))
        titulo.pack(padx=15, pady=(15, 10))

        self.botao_salvar = ctk.CTkButton(self.frame_acoes, text="Salvar", width=largura_botao, height=altura_botao, command=self.salvar_curso)
        self.botao_salvar.pack(fill="x", padx=15, pady=6)

        self.botao_consultar = ctk.CTkButton(self.frame_acoes, text="Consultar", width=largura_botao, height=altura_botao, command=self.consultar_curso)
        self.botao_consultar.pack(fill="x", padx=15, pady=6)

        self.botao_atualizar = ctk.CTkButton(self.frame_acoes, text="Atualizar", width=largura_botao, height=altura_botao, command=self.atualizar_curso)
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
            command=self.excluir_curso,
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

        self.etiqueta_selecao = ctk.CTkLabel(self.frame_acoes, text="Nenhum curso selecionado", wraplength=180)
        self.etiqueta_selecao.pack(fill="x", padx=15, pady=(18, 15))

    # cabeçalho da tabela
    def criar_cabecalho_tabela(self):
        # Cabeçalho da tabela com colunas definidas manualmente.
        cabecalho = ctk.CTkFrame(self.container_lista)
        cabecalho.grid(row=1, column=0, sticky="ew", padx=15, pady=(0, 5))

        self.colunas_tabela = [
            ("ID", 40),
            ("Nome", 130),
            ("Descrição", 180),
            ("Carga Horária", 95),
            ("Professor", 130),
            ("Sala", 70),
            ("Turno", 90),
            ("Duração", 90),
            ("Categoria", 120),
            ("Status", 90),
        ]

        for indice, (coluna, largura) in enumerate(self.colunas_tabela):
            label = ctk.CTkLabel(cabecalho, text=coluna, font=("Arial", 13, "bold"), width=largura)
            label.grid(row=0, column=indice, sticky="ew", padx=4, pady=8)

    # ajusta o scroll vertical da tabela
    def ajustar_scroll(self, event):
        self.canvas_tabela.configure(scrollregion=self.canvas_tabela.bbox("all"))

    def ajustar_largura(self, event):
        self.canvas_tabela.itemconfigure(self.area_tabela_id, width=event.width)

    # pega os dados do formulário e monta um objeto Curso
    def pegar_dados_do_formulario(self):
        # Dicionário com os dados do formulário antes de montar o modelo.
        dados_curso = {
            "nome": self.entradas["nome"].get(),
            "descricao": self.entradas["descricao"].get("1.0", "end").strip(),
            "carga_horaria": self.entradas["carga_horaria"].get(),
            "professor": self.entradas["professor"].get(),
            "sala": self.entradas["sala"].get(),
            "turno": self.entradas["turno"].get(),
            "duracao": self.entradas["duracao"].get(),
            "categoria": self.entradas["categoria"].get(),
            "status": self.entradas["status"].get(),
        }

        return Curso(**dados_curso)

    # salva um novo curso
    def salvar_curso(self):
        # Cria o objeto curso a partir do formulário.
        curso = self.pegar_dados_do_formulario()

        try:
            cadastrar_curso(curso)
        except Exception as erro:
            messagebox.showerror("Erro", f"Falha ao cadastrar curso: {erro}")
            return

        messagebox.showinfo("Sucesso", "Curso cadastrado com sucesso!")
        self.limpar_formulario()
        self.carregar_lista_cursos()

    # atualiza o curso selecionado
    def atualizar_curso(self):
        if self.curso_selecionado_id is None:
            messagebox.showwarning("Atenção", "Selecione um curso na lista para editar.")
            return

        # Reaproveita os campos preenchidos para atualizar o registro.
        curso = self.pegar_dados_do_formulario()

        try:
            atualizar_curso(self.curso_selecionado_id, curso)
        except Exception as erro:
            messagebox.showerror("Erro", f"Falha ao atualizar curso: {erro}")
            return

        messagebox.showinfo("Sucesso", "Curso atualizado com sucesso!")
        self.limpar_formulario()
        self.carregar_lista_cursos()

    # exclui o curso selecionado
    def excluir_curso(self):
        if self.curso_selecionado_id is None:
            messagebox.showwarning("Atenção", "Selecione um curso na lista para excluir.")
            return

        confirmar = messagebox.askyesno("Confirmar", "Deseja realmente excluir este curso?")
        if not confirmar:
            return

        try:
            excluir_curso(self.curso_selecionado_id)
        except Exception as erro:
            messagebox.showerror("Erro", f"Falha ao excluir curso: {erro}")
            return

        messagebox.showinfo("Sucesso", "Curso excluído com sucesso!")
        self.limpar_formulario()
        self.carregar_lista_cursos()

    def consultar_curso(self):
        # Consulta por ID digitado pelo usuário.
        texto_id = simpledialog.askstring("Consultar curso", "Digite o ID do curso:", parent=self)

        if texto_id is None:
            return

        texto_id = texto_id.strip()
        if not texto_id.isdigit():
            messagebox.showwarning("Atenção", "Digite um ID válido.")
            return

        curso = buscar_curso_por_id(int(texto_id))
        if curso is None:
            messagebox.showinfo("Consulta", "Curso não encontrado.")
            return

        self.selecionar_curso(curso)
        self.carregar_lista_cursos()

    # preenche o formulário com o item selecionado
    def selecionar_curso(self, curso):
        # Guarda o ID do curso selecionado.
        self.curso_selecionado_id = curso["id"]

        self.entradas["nome"].delete(0, "end")
        self.entradas["nome"].insert(0, curso.get("nome", ""))
        self.entradas["descricao"].delete("1.0", "end")
        self.entradas["descricao"].insert("1.0", curso.get("descricao", ""))
        self.entradas["carga_horaria"].delete(0, "end")
        self.entradas["carga_horaria"].insert(0, curso.get("carga_horaria", ""))
        self.entradas["professor"].delete(0, "end")
        self.entradas["professor"].insert(0, curso.get("professor", ""))
        self.entradas["sala"].delete(0, "end")
        self.entradas["sala"].insert(0, curso.get("sala", ""))
        self.entradas["turno"].delete(0, "end")
        self.entradas["turno"].insert(0, curso.get("turno", ""))
        self.entradas["duracao"].delete(0, "end")
        self.entradas["duracao"].insert(0, curso.get("duracao", ""))
        self.entradas["categoria"].delete(0, "end")
        self.entradas["categoria"].insert(0, curso.get("categoria", ""))
        self.entradas["status"].delete(0, "end")
        self.entradas["status"].insert(0, curso.get("status", ""))

        self.etiqueta_selecao.configure(text=f"Selecionado: {curso.get('id')} - {curso.get('nome', '')}")

    # limpa os campos do formulário
    def limpar_formulario(self):
        self.curso_selecionado_id = None
        self.etiqueta_selecao.configure(text="Nenhum curso selecionado")

        # Lista de widgets usada para limpar o formulário.
        self.entradas["nome"].delete(0, "end")
        self.entradas["descricao"].delete("1.0", "end")
        self.entradas["carga_horaria"].delete(0, "end")
        self.entradas["professor"].delete(0, "end")
        self.entradas["sala"].delete(0, "end")
        self.entradas["turno"].delete(0, "end")
        self.entradas["duracao"].delete(0, "end")
        self.entradas["categoria"].delete(0, "end")
        self.entradas["status"].delete(0, "end")

    # limpa as linhas antigas da tabela
    def limpar_linhas_tabela(self):
        for widget in self.linhas_tabela:
            widget.destroy()
        self.linhas_tabela = []

    # carrega os cursos do banco e monta a tabela
    def carregar_lista_cursos(self):
        # Lista de cursos retornada do banco.
        cursos = buscar_cursos()
        self.limpar_linhas_tabela()

        if not cursos:
            vazio = ctk.CTkLabel(self.area_tabela, text="Nenhum curso cadastrado ainda.")
            vazio.grid(row=0, column=0, sticky="w", padx=10, pady=10)
            self.linhas_tabela.append(vazio)
            return

        for indice, curso in enumerate(cursos):
            if curso.get("id") == self.curso_selecionado_id:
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
                curso.get("id", ""),
                curso.get("nome", ""),
                curso.get("descricao", ""),
                curso.get("carga_horaria", ""),
                curso.get("professor", ""),
                curso.get("sala", ""),
                curso.get("turno", ""),
                curso.get("duracao", ""),
                curso.get("categoria", ""),
                curso.get("status", ""),
            ]

            for coluna, valor in enumerate(valores):
                label = ctk.CTkLabel(linha, text=str(valor), anchor="w", width=self.colunas_tabela[coluna][1])
                label.grid(row=0, column=coluna, sticky="ew", padx=6, pady=8)
                label.bind("<Button-1>", lambda evento, registro=curso: self.selecionar_curso(registro))

            linha.bind("<Button-1>", lambda evento, registro=curso: self.selecionar_curso(registro))
            self.linhas_tabela.append(linha)