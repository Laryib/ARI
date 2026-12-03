# telas/tela_dashboard.py
# Implementa o contador de período (RF06) e o painel de acompanhamento (RF08).

import customtkinter as ctk


class TelaDashboard:
    def __init__(self, app):
        self.app = app

    def tela_dashboard(self):
        self.app.limpar_tela()
        self.app.configure(fg_color="#FFF6EF")
        ctk.CTkLabel(self.app, text="Painel de acompanhamento", font=("Century Gothic", 21, "bold"), text_color="#7D0000").pack(pady=(15, 8))

        resumo = self.app.banco.obter_resumo_dashboard(self.app.usuario_logado[0])
        if resumo is None:
            ctk.CTkLabel(self.app, text="Você ainda não possui um comportamento cadastrado.", font=("Century Gothic", 13), text_color="#493832", wraplength=450).pack(pady=30)
            ctk.CTkButton(self.app, text="Cadastrar comportamento", fg_color="#792929", command=self.app.tela_comportamento).pack(pady=8)
            ctk.CTkButton(self.app, text="Voltar", fg_color="transparent", text_color="#7D0000", command=self.app.tela_menu_principal).pack(pady=5)
            return

        comportamento = resumo["comportamento"]
        nome = comportamento[5] or comportamento[2]
        ctk.CTkLabel(self.app, text=f"Acompanhamento: {nome}", font=("Century Gothic", 14, "bold"), text_color="#493832").pack(pady=4)

        scroll = ctk.CTkScrollableFrame(self.app, width=520, height=455, fg_color="transparent")
        scroll.pack(padx=15, pady=5, fill="both", expand=True)

        periodo = resumo["periodo"]
        card = ctk.CTkFrame(scroll, fg_color="#792929", corner_radius=14)
        card.pack(fill="x", padx=8, pady=8)
        ctk.CTkLabel(card, text="PERÍODO DESDE A ÚLTIMA OCORRÊNCIA", font=("Century Gothic", 12, "bold"), text_color="#FFF6EF").pack(pady=(12, 2))
        ctk.CTkLabel(card, text=f"{periodo['dias']} dias", font=("Century Gothic", 32, "bold"), text_color="#FFFFFF").pack(pady=2)
        ctk.CTkLabel(card, text=f"{periodo['origem']}: {periodo['data_base']}", font=("Century Gothic", 11), text_color="#FFF6EF").pack(pady=(2, 12))

        metricas = ctk.CTkFrame(scroll, fg_color="transparent")
        metricas.pack(fill="x", padx=5, pady=5)
        self._cartao_metrica(metricas, "Registros realizados", str(resumo["total_registros"]), 0)
        self._cartao_metrica(metricas, "Ocorrências informadas", str(resumo["total_ocorrencias"]), 1)

        if resumo["ultima_ocorrencia"]:
            texto_ultima = f"Última ocorrência informada: {resumo['ultima_ocorrencia']}"
        else:
            texto_ultima = "Ainda não há ocorrência informada nos registros."
        ctk.CTkLabel(scroll, text=texto_ultima, font=("Century Gothic", 12), text_color="#493832", wraplength=460, justify="center").pack(pady=8)

        ctk.CTkLabel(scroll, text="Registros recentes", font=("Century Gothic", 14, "bold"), text_color="#7D0000").pack(pady=(10, 4))
        if not resumo["registros"]:
            ctk.CTkLabel(scroll, text="Ainda não existem dados suficientes para compor o resumo.", font=("Century Gothic", 12), text_color="#493832", wraplength=450).pack(pady=8)
        else:
            for registro in resumo["registros"][:5]:
                if registro[4] is None:
                    status = "Não informado"
                else:
                    status = "Sim" if int(registro[4]) else "Não"
                ctk.CTkLabel(scroll, text=f"{registro[2]}  |  Realizou: {status}  |  Quantidade: {registro[5] or 0}", font=("Century Gothic", 11), text_color="#493832").pack(pady=3)

        ctk.CTkButton(self.app, text="Voltar ao menu", fg_color="transparent", text_color="#7D0000", hover_color="#F2EAE4", command=self.app.tela_menu_principal).pack(pady=5)

    def _cartao_metrica(self, pai, titulo, valor, coluna):
        cartao = ctk.CTkFrame(pai, fg_color="#F5E8E1", corner_radius=12)
        cartao.grid(row=0, column=coluna, padx=5, pady=4, sticky="nsew")
        pai.grid_columnconfigure(coluna, weight=1)
        ctk.CTkLabel(cartao, text=titulo, font=("Century Gothic", 11, "bold"), text_color="#493832", wraplength=190).pack(padx=8, pady=(10, 2))
        ctk.CTkLabel(cartao, text=valor, font=("Century Gothic", 24, "bold"), text_color="#7D0000").pack(pady=(2, 10))
