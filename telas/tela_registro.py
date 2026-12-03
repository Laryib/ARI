# telas/tela_registro.py
# Interface do registro diário e do histórico.

from datetime import datetime
import customtkinter as ctk
from tkinter import messagebox
from modelos.registros import Registro


class TelaRegistro:
    """Responsável pelas telas de registro diário e histórico."""

    def __init__(self, app):
        self.app = app

    def tela_registro_diario(self):
        self.app.limpar_tela()
        self.app.configure(fg_color="#FFF6EF")

        ctk.CTkLabel(self.app, text="Registro diário", font=("Century Gothic", 22, "bold"), text_color="#7D0000").pack(pady=(25, 8))
        ctk.CTkLabel(self.app, text="Data do registro", font=("Century Gothic", 13, "bold"), text_color="#493832").pack(pady=4)

        self.entrada_data = ctk.CTkEntry(self.app, width=380, height=38, placeholder_text="DD/MM/AAAA")
        self.entrada_data.pack(pady=5)
        self.entrada_data.insert(0, datetime.now().strftime("%d/%m/%Y"))

        ctk.CTkLabel(self.app, text="Você realizou esse comportamento nessa data?", font=("Century Gothic", 13, "bold"), text_color="#7D0000").pack(pady=(12, 4))
        self.opcao_realizou = ctk.CTkOptionMenu(self.app, values=["Não", "Sim"], width=380, height=38, fg_color="#792929", button_color="#5C1D1D", button_hover_color="#4A1717", command=self.alternar_quantidade)
        self.opcao_realizou.pack(pady=4)
        self.opcao_realizou.set("Não")

        self.frame_quantidade = ctk.CTkFrame(self.app, fg_color="transparent")
        ctk.CTkLabel(self.frame_quantidade, text="Quantas vezes?", font=("Century Gothic", 12, "bold"), text_color="#493832").pack(pady=(2, 3))
        self.entrada_quantidade = ctk.CTkEntry(self.frame_quantidade, width=380, height=36, placeholder_text="Quantidade")
        self.entrada_quantidade.pack()

        ctk.CTkLabel(self.app, text="Como foi o seu dia?", font=("Century Gothic", 13, "bold"), text_color="#493832").pack(pady=(10, 4))
        self.entrada_descricao = ctk.CTkTextbox(self.app, width=380, height=145, font=("Century Gothic", 13), corner_radius=10)
        self.entrada_descricao.pack(pady=5)

        ctk.CTkButton(self.app, text="Salvar registro", width=380, height=40, fg_color="#792929", hover_color="#6B2424", command=self.salvar_registro).pack(pady=8)
        ctk.CTkButton(self.app, text="Voltar", fg_color="transparent", text_color="#7D0000", hover_color="#F2EAE4", command=self.app.tela_menu_principal).pack(pady=3)

    def alternar_quantidade(self, escolha):
        if escolha == "Sim":
            self.frame_quantidade.pack(before=self.entrada_descricao, pady=3)
        else:
            self.frame_quantidade.pack_forget()
            self.entrada_quantidade.delete(0, "end")

    def salvar_registro(self):
        realizou = self.opcao_realizou.get() == "Sim"
        quantidade = self.entrada_quantidade.get().strip() if realizou else 0
        registro = Registro(
            self.app.usuario_logado[0],
            self.entrada_data.get().strip(),
            self.entrada_descricao.get("1.0", "end").strip(),
            realizou, quantidade
        )

        existente = self.app.banco.consultar_registro_data(registro.id_usuario, registro.data)
        try:
            self.app.banco.cadastrar_registro(registro)
        except ValueError as erro:
            messagebox.showerror("Erro", str(erro))
            return

        mensagem = "Registro atualizado com sucesso!" if existente else "Registro salvo com sucesso!"
        messagebox.showinfo("ARI", mensagem)
        self.app.tela_menu_principal()

    def tela_historico(self):
        self.app.limpar_tela()
        self.app.configure(fg_color="#FFF6EF")
        ctk.CTkLabel(self.app, text="Histórico", font=("Century Gothic", 22, "bold"), text_color="#7D0000").pack(pady=(20, 8))

        registros = self.app.banco.listar_registros(self.app.usuario_logado[0])
        if not registros:
            ctk.CTkLabel(self.app, text="Nenhum registro encontrado.", font=("Century Gothic", 13), text_color="#493832").pack(pady=20)
        else:
            self.lista_registros = ctk.CTkScrollableFrame(self.app, width=510, height=500, fg_color="#FFFFFF")
            self.lista_registros.pack(padx=20, pady=5, fill="both", expand=True)
            for registro in registros:
                quadro = ctk.CTkFrame(self.lista_registros, fg_color="#F5E8E1", corner_radius=10)
                quadro.pack(fill="x", padx=5, pady=6)
                if registro[4] is None:
                    resposta = "Não informado (registro anterior)"
                else:
                    resposta = "Sim" if int(registro[4]) else "Não"
                quantidade = registro[5] or 0
                ctk.CTkLabel(quadro, text=f"Data: {registro[2]}", font=("Century Gothic", 13, "bold"), text_color="#7D0000").pack(anchor="w", padx=12, pady=(8, 3))
                ctk.CTkLabel(quadro, text=f"Realizou: {resposta}  |  Quantidade: {quantidade}", font=("Century Gothic", 12, "bold"), text_color="#493832").pack(anchor="w", padx=12, pady=2)
                ctk.CTkLabel(quadro, text=registro[3], font=("Century Gothic", 12), text_color="#493832", wraplength=440, justify="left").pack(anchor="w", padx=12, pady=4)
                ctk.CTkButton(quadro, text="Excluir registro", width=140, height=28, fg_color="#792929", hover_color="#6B2424", command=lambda id_registro=registro[0]: self.excluir_registro(id_registro)).pack(anchor="e", padx=10, pady=6)

        ctk.CTkButton(self.app, text="Voltar ao menu", fg_color="transparent", text_color="#7D0000", hover_color="#F2EAE4", command=self.app.tela_menu_principal).pack(pady=6)

    def excluir_registro(self, id_registro):
        confirmar = messagebox.askyesno("Confirmar exclusão", "Deseja excluir este registro?")
        if not confirmar:
            return
        self.app.banco.deletar_registro(id_registro, self.app.usuario_logado[0])
        messagebox.showinfo("ARI", "Registro excluído com sucesso!")
        self.tela_historico()
