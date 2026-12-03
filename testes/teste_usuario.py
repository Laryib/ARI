# Testes automatizados do cadastro, consulta, atualização e exclusão de usuários.

import os
import unittest
from banco import Banco
from modelos.usuario import Usuario


class TesteUsuario(unittest.TestCase):
    def setUp(self):
        self.nome_banco = "teste_usuario.db"
        if os.path.exists(self.nome_banco):
            os.remove(self.nome_banco)
        self.banco = Banco(self.nome_banco)
        self.banco.criar_tabelas_usuarios()

    def tearDown(self):
        if os.path.exists(self.nome_banco):
            os.remove(self.nome_banco)

    def test_validar_usuario(self):
        usuario = Usuario("Maria", "maria@email.com", "senha1234")
        usuario.validar_usuario()
        self.assertEqual(usuario.email, "maria@email.com")

    def test_rejeitar_usuario_invalido(self):
        usuario = Usuario("", "maria@email.com", "senha1234")
        with self.assertRaises(ValueError):
            usuario.validar_usuario()

    def test_criar_consultar_atualizar_e_excluir(self):
        usuario = Usuario("Maria", "maria@email.com", "senha1234")
        self.assertTrue(self.banco.cadastrar_usuario(usuario))
        cadastrado = self.banco.consultar_usuario_email("maria@email.com")
        self.assertIsNotNone(cadastrado)

        atualizado = Usuario("Maria Silva", "maria.silva@email.com", "senha5678")
        self.assertTrue(self.banco.atualizar_usuario(cadastrado[0], atualizado))
        consultado = self.banco.consultar_usuario(cadastrado[0])
        self.assertEqual(consultado[1], "Maria Silva")
        self.assertEqual(consultado[2], "maria.silva@email.com")

        self.assertTrue(self.banco.deletar_usuario(cadastrado[0]))
        self.assertIsNone(self.banco.consultar_usuario(cadastrado[0]))

    def test_email_duplicado(self):
        usuario = Usuario("Maria", "maria@email.com", "senha1234")
        self.banco.cadastrar_usuario(usuario)
        with self.assertRaises(ValueError):
            self.banco.cadastrar_usuario(Usuario("Outra pessoa", "maria@email.com", "senha5678"))


if __name__ == "__main__":
    unittest.main()
