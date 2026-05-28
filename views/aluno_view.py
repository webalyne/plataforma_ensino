import customtkinter as ctk
from tkinter import messagebox, simpledialog
import tkinter as tk

from models.aluno import Aluno
from controllers.aluno_controller import (
    atualizar_aluno,
    buscar_aluno_por_id,
    buscar_alunos,
    cadastrar_aluno,
    excluir_aluno,
)


class AlunoView(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master)

        # Variáveis de controle da tela de alunos.
        self.aluno_selecionado_id = None
        self.campos_formulario = []  # Lista usada para guardar os campos do formulário.
        self.linhas_tabela = []

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        self.criar_interface()
        self.carregar_lista_alunos()

    def criar_interface(self):
        # Título principal da tela.
        titulo = ctk.CTkLabel(
            self,
            text="Cadastro de Alunos",
            font=("Arial", 24, "bold")
        )
        titulo.grid(row=0, column=0, sticky="ew", padx=20, pady=(20, 10))

        # Área superior com formulário e painel de ações.
        self.container_superior = ctk.CTkFrame(self)
        self.container_superior.grid(row=1, column=0, sticky="nsew", padx=20, pady=(0, 10))
        self.container_superior.grid_columnconfigure(0, weight=4)
        self.container_superior.grid_columnconfigure(1, weight=1)

        # Formulário com rolagem vertical.
        self.frame_formulario = ctk.CTkScrollableFrame(self.container_superior, height=320)
        self.frame_formulario.grid(row=0, column=0, sticky="nsew", padx=(15, 10), pady=15)
        self.frame_formulario.grid_columnconfigure(0, weight=1)
        self.frame_formulario.grid_columnconfigure(1, weight=1)

        # Painel lateral com os botões de operação.
        self.frame_acoes = ctk.CTkFrame(self.container_superior)
        self.frame_acoes.grid(row=0, column=1, sticky="ns", padx=(10, 15), pady=15)

        self.criar_formulario()
        self.criar_botoes_acao()

        # Área inferior com a lista de alunos.
        self.container_lista = ctk.CTkFrame(self)
        self.container_lista.grid(row=2, column=0, sticky="nsew", padx=20, pady=(0, 20))
        self.container_lista.grid_columnconfigure(0, weight=1)
        self.container_lista.grid_rowconfigure(2, weight=1)

        titulo_lista = ctk.CTkLabel(self.container_lista, text="Lista de Alunos", font=("Arial", 18, "bold"))
        titulo_lista.grid(row=0, column=0, sticky="w", padx=15, pady=(15, 5))

        self.criar_cabecalho_tabela()

        self.quadro_tabela = ctk.CTkFrame(self.container_lista)
        self.quadro_tabela.grid(row=2, column=0, sticky="nsew", padx=15, pady=(0, 15))
        self.quadro_tabela.grid_rowconfigure(0, weight=1)
        self.quadro_tabela.grid_columnconfigure(0, weight=1)

        self.canvas_tabela = tk.Canvas(self.quadro_tabela, highlightthickness=0, bg="#2b2b2b")
        self.scroll_y = tk.Scrollbar(self.quadro_tabela, orient="vertical", command=self.canvas_tabela.yview)

        self.canvas_tabela.configure(yscrollcommand=self.scroll_y.set)

        self.canvas_tabela.grid(row=0, column=0, sticky="nsew")
        self.scroll_y.grid(row=0, column=1, sticky="ns")

        self.area_tabela = ctk.CTkFrame(self.canvas_tabela)
        self.area_tabela_id = self.canvas_tabela.create_window((0, 0), window=self.area_tabela, anchor="nw")

        self.area_tabela.bind("<Configure>", self.ajustar_scroll)
        self.canvas_tabela.bind("<Configure>", self.ajustar_largura)

    def criar_formulario(self):
        # Lista de campos do formulário, usada para organizar a montagem da interface.
        campos = [
            ("Nome", "nome"),
            ("CPF", "cpf"),
            ("RG", "rg"),
            ("Data de Nascimento", "data_nascimento"),
            ("Telefone", "telefone"),
            ("Email", "email"),
            ("Endereço", "endereco"),
            ("Cidade", "cidade"),
            ("Estado", "estado"),
        ]

        self.entradas = {}

        for indice, (rotulo, chave) in enumerate(campos):
            linha = (indice // 2) * 2
            coluna = indice % 2

            label = ctk.CTkLabel(self.frame_formulario, text=rotulo)
            label.grid(row=linha, column=coluna, sticky="w", padx=10, pady=(8, 2))

            entrada = ctk.CTkEntry(self.frame_formulario)
            entrada.grid(row=linha + 1, column=coluna, sticky="ew", padx=10, pady=(0, 8))

            self.entradas[chave] = entrada
            self.campos_formulario.append((chave, label, entrada))

        # Lista explícita dos widgets principais do formulário.
        self.widgets_formulario = [entrada for _, entrada in self.entradas.items()]

    def criar_botoes_acao(self):
        # Botões de ação da entidade aluno.
        largura_botao = 180
        altura_botao = 40

        titulo = ctk.CTkLabel(self.frame_acoes, text="Ações", font=("Arial", 18, "bold"))
        titulo.pack(padx=15, pady=(15, 10))

        self.botao_salvar = ctk.CTkButton(self.frame_acoes, text="Salvar", width=largura_botao, height=altura_botao, command=self.salvar_aluno)
        self.botao_salvar.pack(fill="x", padx=15, pady=6)

        self.botao_consultar = ctk.CTkButton(self.frame_acoes, text="Consultar", width=largura_botao, height=altura_botao, command=self.consultar_aluno)
        self.botao_consultar.pack(fill="x", padx=15, pady=6)

        self.botao_atualizar = ctk.CTkButton(self.frame_acoes, text="Atualizar", width=largura_botao, height=altura_botao, command=self.atualizar_aluno)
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
            command=self.excluir_aluno,
        )
        self.botao_excluir.pack(fill="x", padx=15, pady=6)

        # Lista dos botões criados neste painel.
        self.botoes_acao = [
            self.botao_salvar,
            self.botao_consultar,
            self.botao_atualizar,
            self.botao_limpar,
            self.botao_excluir,
        ]

        self.etiqueta_selecao = ctk.CTkLabel(self.frame_acoes, text="Nenhum aluno selecionado", wraplength=180)
        self.etiqueta_selecao.pack(fill="x", padx=15, pady=(18, 15))

    def criar_cabecalho_tabela(self):
        # Cabeçalho da tabela com largura definida para cada coluna.
        cabecalho = ctk.CTkFrame(self.container_lista)
        cabecalho.grid(row=1, column=0, sticky="ew", padx=15, pady=(0, 5))

        self.colunas_tabela = [
            ("ID", 60),
            ("Nome", 150),
            ("CPF", 120),
            ("RG", 120),
            ("Data Nasc.", 120),
            ("Telefone", 130),
            ("Email", 180),
            ("Endereco", 180),
            ("Cidade", 130),
            ("Estado", 120),
        ]

        for indice, (coluna, largura) in enumerate(self.colunas_tabela):
            label = ctk.CTkLabel(cabecalho, text=coluna, font=("Arial", 13, "bold"), width=largura)
            label.grid(row=0, column=indice, sticky="ew", padx=4, pady=8)

    def ajustar_scroll(self, event):
        self.canvas_tabela.configure(scrollregion=self.canvas_tabela.bbox("all"))

    def ajustar_largura(self, event):
        self.canvas_tabela.itemconfigure(self.area_tabela_id, height=event.height)

    def pegar_dados_do_formulario(self):
        # Dicionário com os dados do formulário antes de montar o modelo.
        dados_aluno = {
            "nome": self.entradas["nome"].get(),
            "cpf": self.entradas["cpf"].get(),
            "rg": self.entradas["rg"].get(),
            "data_nascimento": self.entradas["data_nascimento"].get(),
            "telefone": self.entradas["telefone"].get(),
            "email": self.entradas["email"].get(),
            "endereco": self.entradas["endereco"].get(),
            "cidade": self.entradas["cidade"].get(),
            "estado": self.entradas["estado"].get(),
        }

        return Aluno(**dados_aluno)

    def salvar_aluno(self):
        # Cria o objeto de aluno a partir do formulário.
        aluno = self.pegar_dados_do_formulario()

        try:
            cadastrar_aluno(aluno)
        except Exception as erro:
            messagebox.showerror("Erro", f"Falha ao cadastrar aluno: {erro}")
            return

        messagebox.showinfo("Sucesso", "Aluno cadastrado com sucesso!")
        self.limpar_formulario()
        self.carregar_lista_alunos()

    def atualizar_aluno(self):
        if self.aluno_selecionado_id is None:
            messagebox.showwarning("Atenção", "Selecione um aluno na lista para editar.")
            return

        # Reaproveita os dados digitados para atualizar o registro.
        aluno = self.pegar_dados_do_formulario()

        try:
            atualizar_aluno(self.aluno_selecionado_id, aluno)
        except Exception as erro:
            messagebox.showerror("Erro", f"Falha ao atualizar aluno: {erro}")
            return

        messagebox.showinfo("Sucesso", "Aluno atualizado com sucesso!")
        self.limpar_formulario()
        self.carregar_lista_alunos()

    def excluir_aluno(self):
        if self.aluno_selecionado_id is None:
            messagebox.showwarning("Atenção", "Selecione um aluno na lista para excluir.")
            return

        confirmar = messagebox.askyesno("Confirmar", "Deseja realmente excluir este aluno?")
        if not confirmar:
            return

        try:
            excluir_aluno(self.aluno_selecionado_id)
        except Exception as erro:
            messagebox.showerror("Erro", f"Falha ao excluir aluno: {erro}")
            return

        messagebox.showinfo("Sucesso", "Aluno excluído com sucesso!")
        self.limpar_formulario()
        self.carregar_lista_alunos()

    def consultar_aluno(self):
        # Consulta simples por ID digitado pelo usuário.
        texto_id = simpledialog.askstring("Consultar aluno", "Digite o ID do aluno:", parent=self)

        if texto_id is None:
            return

        texto_id = texto_id.strip()
        if not texto_id.isdigit():
            messagebox.showwarning("Atenção", "Digite um ID válido.")
            return

        aluno = buscar_aluno_por_id(int(texto_id))
        if aluno is None:
            messagebox.showinfo("Consulta", "Aluno não encontrado.")
            return

        self.selecionar_aluno(aluno)
        self.carregar_lista_alunos()

    def selecionar_aluno(self, aluno):
        # Guarda o ID do aluno selecionado para editar ou excluir.
        self.aluno_selecionado_id = aluno["id"]

        self.entradas["nome"].delete(0, "end")
        self.entradas["nome"].insert(0, aluno.get("nome", ""))
        self.entradas["cpf"].delete(0, "end")
        self.entradas["cpf"].insert(0, aluno.get("cpf", ""))
        self.entradas["rg"].delete(0, "end")
        self.entradas["rg"].insert(0, aluno.get("rg", ""))
        self.entradas["data_nascimento"].delete(0, "end")
        self.entradas["data_nascimento"].insert(0, aluno.get("data_nascimento", ""))
        self.entradas["telefone"].delete(0, "end")
        self.entradas["telefone"].insert(0, aluno.get("telefone", ""))
        self.entradas["email"].delete(0, "end")
        self.entradas["email"].insert(0, aluno.get("email", ""))
        self.entradas["endereco"].delete(0, "end")
        self.entradas["endereco"].insert(0, aluno.get("endereco", ""))
        self.entradas["cidade"].delete(0, "end")
        self.entradas["cidade"].insert(0, aluno.get("cidade", ""))
        self.entradas["estado"].delete(0, "end")
        self.entradas["estado"].insert(0, aluno.get("estado", ""))

        self.etiqueta_selecao.configure(text=f"Selecionado: {aluno.get('id')} - {aluno.get('nome', '')}")

    def limpar_formulario(self):
        self.aluno_selecionado_id = None
        self.etiqueta_selecao.configure(text="Nenhum aluno selecionado")

        # Lista de widgets usada para limpar todos os campos do formulário.
        for chave, entrada in self.entradas.items():
            entrada.delete(0, "end")

    def limpar_linhas_tabela(self):
        for widget in self.linhas_tabela:
            widget.destroy()
        self.linhas_tabela = []

    def carregar_lista_alunos(self):
        # Lista de alunos retornada do banco.
        alunos = buscar_alunos()
        self.limpar_linhas_tabela()

        if not alunos:
            vazio = ctk.CTkLabel(self.area_tabela, text="Nenhum aluno cadastrado ainda.")
            vazio.grid(row=0, column=0, sticky="w", padx=10, pady=10)
            self.linhas_tabela.append(vazio)
            return

        for indice, aluno in enumerate(alunos):
            if aluno.get("id") == self.aluno_selecionado_id:
                cor_fundo = "#3a3a3a"
            elif indice % 2 == 0:
                cor_fundo = "#2f2f2f"
            else:
                cor_fundo = "#262626"

            linha = ctk.CTkFrame(self.area_tabela, fg_color=cor_fundo, corner_radius=8)
            linha.grid(row=indice, column=0, sticky="ew", padx=5, pady=4)
            # Lista com os valores apresentados em cada linha da tabela.
            for coluna_indice, (_, largura) in enumerate(self.colunas_tabela):
                linha.grid_columnconfigure(coluna_indice, weight=0, minsize=largura)

            valores = [
                aluno.get("id", ""),
                aluno.get("nome", ""),
                aluno.get("cpf", ""),
                aluno.get("rg", ""),
                aluno.get("data_nascimento", ""),
                aluno.get("telefone", ""),
                aluno.get("email", ""),
                aluno.get("endereco", ""),
                aluno.get("cidade", ""),
                aluno.get("estado", ""),
            ]

            for coluna, valor in enumerate(valores):
                label = ctk.CTkLabel(linha, text=str(valor), anchor="w", width=self.colunas_tabela[coluna][1])
                label.grid(row=0, column=coluna, sticky="ew", padx=6, pady=8)
                label.bind("<Button-1>", lambda evento, registro=aluno: self.selecionar_aluno(registro))

            linha.bind("<Button-1>", lambda evento, registro=aluno: self.selecionar_aluno(registro))
            self.linhas_tabela.append(linha)
