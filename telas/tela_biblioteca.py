# telas/tela_biblioteca.py
# Integração com a API da Open Library e biblioteca pessoal 

import json
import urllib.parse
import urllib.request
import webbrowser
import customtkinter as ctk
from tkinter import messagebox


class TelaBiblioteca:
    STATUS = ["Estou lendo", "Já li", "Na espera"]

    def __init__(self, app):
        self.app = app
        self.resultados = []

    def tela_biblioteca(self):
        self.app.limpar_tela()
        self.app.configure(fg_color="#FFF6EF")
        ctk.CTkButton(self.app, text="← Voltar às atividades", width=160, fg_color="transparent", text_color="#7D0000", hover_color="#F5E8E1", command=self.voltar_atividades).pack(anchor="w", padx=20, pady=(8, 0))
        ctk.CTkLabel(self.app, text="Biblioteca digital", font=("Century Gothic", 22, "bold"), text_color="#7D0000").pack(pady=(15, 5))
        ctk.CTkLabel(self.app, text="Pesquise livros por título ou autor.", font=("Century Gothic", 12), text_color="#493832").pack(pady=3)

        linha = ctk.CTkFrame(self.app, fg_color="transparent")
        linha.pack(fill="x", padx=25, pady=7)
        self.entrada_pesquisa = ctk.CTkEntry(linha, width=350, placeholder_text="Título ou autor")
        self.entrada_pesquisa.pack(side="left", padx=(0, 6))
        ctk.CTkButton(linha, text="Buscar", width=90, fg_color="#792929", command=self.buscar_livros).pack(side="left")

        ctk.CTkButton(self.app, text="Minha biblioteca", width=440, fg_color="#3F5AA1", hover_color="#31477F", command=self.tela_minhas_leituras).pack(pady=4)
        self.mensagem = ctk.CTkLabel(self.app, text="Os resultados da pesquisa aparecerão abaixo.", font=("Century Gothic", 11), text_color="#493832")
        self.mensagem.pack(pady=3)
        self.area_resultados = ctk.CTkScrollableFrame(self.app, width=520, height=430, fg_color="transparent")
        self.area_resultados.pack(padx=18, pady=5, fill="both", expand=True)

    def buscar_livros(self):
        termo = self.entrada_pesquisa.get().strip()
        if not termo:
            messagebox.showwarning("Biblioteca", "Informe um título ou autor para pesquisar.")
            return

        self.mensagem.configure(text="Consultando a Open Library...")
        for widget in self.area_resultados.winfo_children():
            widget.destroy()

        parametros = urllib.parse.urlencode({
            "q": termo,
            "fields": "key,title,author_name,first_publish_year,cover_i,ebook_access,has_fulltext,ia",
            "limit": 10
        })
        url = "https://openlibrary.org/search.json?" + parametros
        requisicao = urllib.request.Request(url, headers={"User-Agent": "ARI-AcademicProject/1.0 (educational use)"})
        try:
            with urllib.request.urlopen(requisicao, timeout=10) as resposta:
                dados = json.loads(resposta.read().decode("utf-8"))
        except Exception as erro:
            self.mensagem.configure(text="A pesquisa não pôde ser realizada. Verifique sua conexão e tente novamente.")
            messagebox.showerror("Open Library", f"Não foi possível consultar a API.\n{erro}")
            return

        self.resultados = []
        for doc in dados.get("docs", []):
            chave = doc.get("key", "")
            if not chave.startswith("/works/"):
                continue
            tipo_acesso = doc.get("ebook_access", "não informado")
            acesso_legivel = {
                "public": "Leitura digital pública",
                "borrowable": "Disponível para empréstimo digital",
                "printdisabled": "Acesso restrito",
                "no_ebook": "Sem versão digital indicada"
            }.get(tipo_acesso, "Não informado")
            livro = {
                "olid": chave.split("/")[-1],
                "titulo": doc.get("title") or "Título não informado",
                "autor": ", ".join(doc.get("author_name", [])[:3]) or "Autor não informado",
                "ano": str(doc.get("first_publish_year", "")) or "Não informado",
                "capa_url": f"https://covers.openlibrary.org/b/id/{doc['cover_i']}-M.jpg" if doc.get("cover_i") else None,
                "link": "https://openlibrary.org" + chave,
                "acesso": acesso_legivel
            }
            self.resultados.append(livro)

        if not self.resultados:
            self.mensagem.configure(text="Nenhum livro encontrado para essa pesquisa.")
            return

        self.mensagem.configure(text=f"{len(self.resultados)} resultado(s) encontrado(s).")
        for livro in self.resultados:
            self._cartao_resultado(livro)

    def _cartao_resultado(self, livro):
        card = ctk.CTkFrame(self.area_resultados, fg_color="#F5E8E1", corner_radius=10)
        card.pack(fill="x", padx=4, pady=6)
        ctk.CTkLabel(card, text=livro["titulo"], font=("Century Gothic", 13, "bold"), text_color="#7D0000", wraplength=440, justify="left").pack(anchor="w", padx=12, pady=(8, 2))
        ctk.CTkLabel(card, text=f"Autor: {livro['autor']}\nAno: {livro['ano']}\nAcesso digital: {livro['acesso']}", font=("Century Gothic", 11), text_color="#493832", wraplength=440, justify="left").pack(anchor="w", padx=12, pady=2)
        if livro["capa_url"]:
            ctk.CTkButton(card, text="Ver capa", width=85, height=26, fg_color="#3F5AA1", command=lambda url=livro["capa_url"]: webbrowser.open(url)).pack(anchor="w", padx=12, pady=2)
        acoes = ctk.CTkFrame(card, fg_color="transparent")
        acoes.pack(fill="x", padx=8, pady=(3, 8))
        status = ctk.CTkOptionMenu(acoes, values=self.STATUS, width=140, height=30, fg_color="#792929", button_color="#5C1D1D")
        status.set("Na espera")
        status.pack(side="left", padx=4)
        ctk.CTkButton(acoes, text="Adicionar", width=100, height=30, fg_color="#792929", command=lambda item=livro, campo=status: self.adicionar_livro(item, campo.get())).pack(side="left", padx=4)
        ctk.CTkButton(acoes, text="Abrir", width=75, height=30, fg_color="#3F5AA1", command=lambda url=livro["link"]: webbrowser.open(url)).pack(side="left", padx=4)

    def adicionar_livro(self, livro, status):
        inserido = self.app.banco.salvar_livro(self.app.usuario_logado[0], livro, status)
        if inserido:
            messagebox.showinfo("Biblioteca", "Livro adicionado à sua biblioteca pessoal!")
        else:
            messagebox.showinfo("Biblioteca", "Esse livro já está na sua biblioteca pessoal.")

    def tela_minhas_leituras(self):
        self.app.limpar_tela()
        self.app.configure(fg_color="#FFF6EF")
        ctk.CTkButton(self.app, text="← Voltar à biblioteca digital", width=190, fg_color="transparent", text_color="#7D0000", hover_color="#F5E8E1", command=self.tela_biblioteca).pack(anchor="w", padx=20, pady=(8, 0))
        ctk.CTkLabel(self.app, text="Minha biblioteca", font=("Century Gothic", 22, "bold"), text_color="#7D0000").pack(pady=(15, 8))
        livros = self.app.banco.listar_livros(self.app.usuario_logado[0])
        if not livros:
            ctk.CTkLabel(self.app, text="Você ainda não adicionou livros.", font=("Century Gothic", 12), text_color="#493832").pack(pady=20)
        else:
            area = ctk.CTkScrollableFrame(self.app, width=520, height=510, fg_color="transparent")
            area.pack(padx=18, pady=5, fill="both", expand=True)
            for livro in livros:
                card = ctk.CTkFrame(area, fg_color="#F5E8E1", corner_radius=10)
                card.pack(fill="x", padx=4, pady=6)
                ctk.CTkLabel(card, text=livro[2], font=("Century Gothic", 13, "bold"), text_color="#7D0000", wraplength=440).pack(anchor="w", padx=12, pady=(8, 2))
                ctk.CTkLabel(card, text=f"Autor: {livro[3] or 'Não informado'}  |  Ano: {livro[4] or 'Não informado'}", font=("Century Gothic", 11), text_color="#493832", wraplength=440).pack(anchor="w", padx=12, pady=2)
                acoes = ctk.CTkFrame(card, fg_color="transparent")
                acoes.pack(fill="x", padx=8, pady=7)
                seletor = ctk.CTkOptionMenu(acoes, values=self.STATUS, width=140, height=30, fg_color="#792929", button_color="#5C1D1D", command=lambda novo, id_livro=livro[0]: self.atualizar_status(id_livro, novo))
                seletor.set(livro[7])
                seletor.pack(side="left", padx=4)
                ctk.CTkButton(acoes, text="Abrir", width=80, height=30, fg_color="#3F5AA1", command=lambda url=livro[6]: webbrowser.open(url)).pack(side="left", padx=4)
                ctk.CTkButton(acoes, text="Remover", width=85, height=30, fg_color="#792929", command=lambda id_livro=livro[0]: self.remover_livro(id_livro)).pack(side="left", padx=4)
        
    def atualizar_status(self, id_livro, status):
        self.app.banco.atualizar_status_livro(id_livro, self.app.usuario_logado[0], status)

    def remover_livro(self, id_livro):
        if messagebox.askyesno("Remover livro", "Deseja remover este livro da sua biblioteca?"):
            self.app.banco.deletar_livro(id_livro, self.app.usuario_logado[0])
            self.tela_minhas_leituras()

    def voltar_atividades(self):
        from telas.tela_atividades import TelaAtividades
        TelaAtividades(self.app).tela_atividades()
