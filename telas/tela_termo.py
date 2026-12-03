# telas/tela_termo.py
# Minigame TERMO: descubra uma palavra de cinco letras em seis tentativas.

import random
import unicodedata
import customtkinter as ctk
from tkinter import messagebox


class TelaTermo:
    PALAVRAS = ["LIVRO", "MUNDO", "SONHO", "TEMPO", "LAPIS", "FELIZ", "FORTE", "CALMA", "PODER", "VERDE", "PRAIA", "NUVEM"]
    VERDE = "#538D4E"
    AMARELO = "#B59F3B"
    CINZA = "#777777"

    def __init__(self, app):
        self.app = app
        self.tentativas = []
        self.palavra = random.choice(self.PALAVRAS)
        self.encerrado = False

    def normalizar(self, texto):
        texto = unicodedata.normalize("NFD", texto.upper())
        return "".join(letra for letra in texto if unicodedata.category(letra) != "Mn")

    def tela_jogo(self):
        self.app.limpar_tela()
        self.app.configure(fg_color="#FFF6EF")
        ctk.CTkLabel(self.app, text="TERMO", font=("Century Gothic", 25, "bold"), text_color="#7D0000").pack(pady=(15, 3))
        ctk.CTkLabel(self.app, text="Descubra a palavra de cinco letras em até seis tentativas.", font=("Century Gothic", 11), text_color="#493832").pack(pady=2)

        self.grade = ctk.CTkFrame(self.app, fg_color="transparent")
        self.grade.pack(pady=10)
        self.celulas = []
        for linha in range(6):
            linha_celulas = []
            for coluna in range(5):
                label = ctk.CTkLabel(self.grade, text=" ", width=48, height=42, fg_color="#D8CEC8", corner_radius=5, text_color="#FFFFFF", font=("Century Gothic", 19, "bold"))
                label.grid(row=linha, column=coluna, padx=3, pady=3)
                linha_celulas.append(label)
            self.celulas.append(linha_celulas)

        self.entrada = ctk.CTkEntry(self.app, width=260, height=38, placeholder_text="Digite uma palavra")
        self.entrada.pack(pady=4)
        self.botao_enviar = ctk.CTkButton(self.app, text="Enviar tentativa", width=260, fg_color="#792929", hover_color="#6B2424", command=self.enviar_tentativa)
        self.botao_enviar.pack(pady=4)
        self.status = ctk.CTkLabel(self.app, text="Verde: letra e posição certas | Amarelo: letra em outra posição | Cinza: letra ausente", font=("Century Gothic", 10), text_color="#493832", wraplength=500)
        self.status.pack(pady=5)
        self.botao_novo = ctk.CTkButton(self.app, text="Jogar novamente", width=260, fg_color="#3F5AA1", command=self.novo_jogo, state="disabled")
        self.botao_novo.pack(pady=5)
        ctk.CTkButton(self.app, text="Voltar às atividades", fg_color="transparent", text_color="#7D0000", command=self.voltar_atividades).pack(pady=3)
        self.entrada.focus()

    def enviar_tentativa(self):
        if self.encerrado:
            return
        tentativa = self.normalizar(self.entrada.get().strip())
        if len(tentativa) != 5 or not tentativa.isalpha():
            messagebox.showwarning("TERMO", "Digite uma palavra com exatamente cinco letras.")
            return

        linha = len(self.tentativas)
        resultado = [self.CINZA] * 5
        restantes = {}
        for letra in self.palavra:
            restantes[letra] = restantes.get(letra, 0) + 1

        for i, letra in enumerate(tentativa):
            if letra == self.palavra[i]:
                resultado[i] = self.VERDE
                restantes[letra] -= 1
        for i, letra in enumerate(tentativa):
            if resultado[i] != self.VERDE and restantes.get(letra, 0) > 0:
                resultado[i] = self.AMARELO
                restantes[letra] -= 1

        for i, letra in enumerate(tentativa):
            self.celulas[linha][i].configure(text=letra, fg_color=resultado[i])

        self.tentativas.append(tentativa)
        self.entrada.delete(0, "end")
        if tentativa == self.palavra:
            self.encerrar(f"Você acertou em {len(self.tentativas)} tentativa(s)!")
        elif len(self.tentativas) == 6:
            self.encerrar(f"As tentativas acabaram. A palavra era {self.palavra}.")

    def encerrar(self, mensagem):
        self.encerrado = True
        self.entrada.configure(state="disabled")
        self.botao_enviar.configure(state="disabled")
        self.botao_novo.configure(state="normal")
        self.status.configure(text=mensagem, font=("Century Gothic", 13, "bold"))
        messagebox.showinfo("TERMO", mensagem)

    def novo_jogo(self):
        self.tentativas = []
        self.palavra = random.choice(self.PALAVRAS)
        self.encerrado = False
        self.tela_jogo()

    def voltar_atividades(self):
        from telas.tela_atividades import TelaAtividades
        TelaAtividades(self.app).tela_atividades()
