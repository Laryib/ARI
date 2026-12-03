# modelos/registros.py
# Este arquivo define a classe Registro, responsável pelos dados do acompanhamento diário.

from datetime import datetime


class Registro:
    """Representa um registro diário associado ao usuário."""

    def __init__(self, id_usuario, data, descricao, realizou=False, quantidade=0):
        self.id_usuario = id_usuario
        self.data = data
        self.descricao = descricao
        self.realizou = bool(realizou)
        self.quantidade = quantidade

    def validar_registro(self):
        """Valida a data, a descrição e a quantidade informada."""
        try:
            datetime.strptime(self.data, "%d/%m/%Y")
        except (ValueError, TypeError):
            raise ValueError("Informe uma data válida no formato DD/MM/AAAA.")

        if not isinstance(self.descricao, str) or not self.descricao.strip():
            raise ValueError("A descrição do registro não pode ficar vazia.")

        try:
            self.quantidade = int(self.quantidade)
        except (TypeError, ValueError):
            raise ValueError("Informe uma quantidade válida.")

        if self.quantidade < 0:
            raise ValueError("A quantidade não pode ser negativa.")

        if self.realizou and self.quantidade < 1:
            raise ValueError("Informe quantas vezes o comportamento ocorreu.")

        if not self.realizou:
            self.quantidade = 0
