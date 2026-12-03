# Testes automatizados do CRUD de comportamentos.

import os
import unittest
from banco import Banco
from modelos.usuario import Usuario
from modelos.comportamentos import Comportamento


class TesteComportamento(unittest.TestCase):
    def setUp(self):
        self.nome_banco = "teste_comportamentos.db"
        if os.path.exists(self.nome_banco):
            os.remove(self.nome_banco)
        self.banco = Banco(self.nome_banco)
        self.banco.criar_tabelas_usuarios()
        self.banco.criar_tabelas_comportamentos()
        self.banco.cadastrar_usuario(Usuario("Pessoa Teste", "pessoa@teste.com", "senha1234"))
        self.id_usuario = self.banco.consultar_usuario_email("pessoa@teste.com")[0]

    def tearDown(self):
        if os.path.exists(self.nome_banco):
            os.remove(self.nome_banco)

    def test_cadastrar_consultar_atualizar_excluir(self):
        comportamento = Comportamento(self.id_usuario, "Álcool", "Substâncias", "25/11/2026", "Aurora")
        self.assertTrue(self.banco.cadastrar_comportamento(comportamento))
        cadastrado = self.banco.consultar_comportamento(self.id_usuario)
        self.assertEqual(cadastrado[2], "Álcool")

        atualizado = Comportamento(self.id_usuario, "Jogos de azar", "Comportamentos", "26/11/2026", None)
        self.assertTrue(self.banco.atualizar_comportamento(self.id_usuario, atualizado))
        self.assertEqual(self.banco.consultar_comportamento(self.id_usuario)[2], "Jogos de azar")

        self.assertTrue(self.banco.deletar_comportamento(self.id_usuario))
        self.assertIsNone(self.banco.consultar_comportamento(self.id_usuario))

    def test_impedir_mais_de_um_comportamento_por_usuario(self):
        primeiro = Comportamento(self.id_usuario, "Álcool", "Substâncias", "25/11/2026", None)
        segundo = Comportamento(self.id_usuario, "Jogos de azar", "Comportamentos", "25/11/2026", None)
        self.banco.cadastrar_comportamento(primeiro)
        with self.assertRaises(ValueError):
            self.banco.cadastrar_comportamento(segundo)


if __name__ == "__main__":
    unittest.main()
