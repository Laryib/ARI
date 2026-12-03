# telas/tela_atividades.py
# Atividades alternativas de apoio cognitivo 

import customtkinter as ctk


class TelaAtividades:
    def __init__(self, app):
        self.app = app
        self.atividades = [
            {
                "nome": "Escrita livre",
                "descricao": "Organize pensamentos e registre como você está se sentindo.",
                "detalhe": (
                    "Reserve alguns minutos para escrever sem se preocupar com ortografia ou formato.\n\n"
                    "Sugestões:\n"
                    "• O que estou sentindo neste momento?\n"
                    "• O que aconteceu antes de eu sentir vontade de repetir um hábito?\n"
                    "• Que outra atividade posso experimentar agora?"
                ),
                "acao": "escrita"
            },
            {
                "nome": "Leitura",
                "descricao": "Explore livros e encontre uma leitura de seu interesse.",
                "detalhe": "Escolha um livro, consulte suas informações e organize sua leitura na biblioteca pessoal do ARI.",
                "acao": "biblioteca"
            },
            {
                "nome": "Jogo de palavras",
                "descricao": "Exercite atenção e vocabulário com um desafio de palavras.",
                "detalhe": "Descubra a palavra secreta de cinco letras usando até seis tentativas.",
                "acao": "termo"
            },
            {
                "nome": "Pausa consciente",
                "descricao": "Faça uma pausa breve e observe o ambiente ao seu redor.",
                "detalhe": "Interrompa por um instante o que está fazendo. Observe cinco coisas que consegue ver, quatro que consegue tocar e três sons que consegue ouvir. Retome suas atividades no seu próprio ritmo.",
                "acao": "pausa"
            }
        ]

    def tela_atividades(self):
        self.app.limpar_tela()
        self.app.configure(fg_color="#FFF6EF")
        ctk.CTkLabel(self.app, text="Atividades alternativas", font=("Century Gothic", 22, "bold"), text_color="#7D0000").pack(pady=(18, 5))
        ctk.CTkLabel(self.app, text="Escolha uma atividade para explorar.", font=("Century Gothic", 12), text_color="#493832").pack(pady=4)

        lista = ctk.CTkScrollableFrame(self.app, width=510, height=500, fg_color="transparent")
        lista.pack(padx=20, pady=8, fill="both", expand=True)
        for atividade in self.atividades:
            card = ctk.CTkFrame(lista, fg_color="#F5E8E1", corner_radius=12)
            card.pack(fill="x", padx=5, pady=7)
            ctk.CTkLabel(card, text=atividade["nome"], font=("Century Gothic", 15, "bold"), text_color="#7D0000").pack(anchor="w", padx=14, pady=(10, 2))
            ctk.CTkLabel(card, text=atividade["descricao"], font=("Century Gothic", 12), text_color="#493832", wraplength=440, justify="left").pack(anchor="w", padx=14, pady=3)
            ctk.CTkButton(card, text="Ver detalhes", width=150, height=30, fg_color="#792929", hover_color="#6B2424", command=lambda item=atividade: self.tela_detalhes(item)).pack(anchor="e", padx=12, pady=(4, 10))

        ctk.CTkButton(self.app, text="Voltar ao menu", fg_color="transparent", text_color="#7D0000", hover_color="#F2EAE4", command=self.app.tela_menu_principal).pack(pady=5)

    def tela_detalhes(self, atividade):
        self.app.limpar_tela()
        self.app.configure(fg_color="#FFF6EF")
        ctk.CTkLabel(self.app, text=atividade["nome"], font=("Century Gothic", 22, "bold"), text_color="#7D0000").pack(pady=(35, 12))
        ctk.CTkLabel(self.app, text=atividade["detalhe"], font=("Century Gothic", 13), text_color="#493832", wraplength=470, justify="left").pack(padx=45, pady=15)

        if atividade["acao"] == "escrita":
            self.campo_escrita = ctk.CTkTextbox(self.app, width=450, height=190, font=("Century Gothic", 13))
            self.campo_escrita.pack(pady=8)
            ctk.CTkLabel(self.app, text="Este espaço é temporário e não salva o texto no banco de dados.", font=("Century Gothic", 10), text_color="#76645D").pack(pady=2)
            ctk.CTkButton(self.app, text="Concluir atividade", fg_color="#792929", command=self.tela_atividades).pack(pady=8)
        else:
            if atividade["acao"] == "biblioteca":
                comando = self._abrir_biblioteca
                texto = "Abrir biblioteca digital"
            elif atividade["acao"] == "termo":
                comando = self._abrir_termo
                texto = "Iniciar jogo TERMO"
            else:
                comando = self.tela_atividades
                texto = "Concluir pausa"
            ctk.CTkButton(self.app, text=texto, width=300, fg_color="#792929", hover_color="#6B2424", command=comando).pack(pady=10)

        ctk.CTkButton(self.app, text="Voltar às atividades", fg_color="transparent", text_color="#7D0000", command=self.tela_atividades).pack(pady=5)

    def _abrir_biblioteca(self):
        from telas.tela_biblioteca import TelaBiblioteca
        TelaBiblioteca(self.app).tela_biblioteca()

    def _abrir_termo(self):
        from telas.tela_termo import TelaTermo
        TelaTermo(self.app).tela_jogo()
