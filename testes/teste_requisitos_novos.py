# Testes básicos dos requisitos RF03, RF06, RF08 e RF09.
import os
import unittest
from datetime import date, timedelta
from banco import Banco
from modelos.usuario import Usuario
from modelos.comportamentos import Comportamento
from modelos.registros import Registro


class TesteNovosRequisitos(unittest.TestCase):
    def setUp(self):
        self.nome_banco = "teste_requisitos_ari.db"
        if os.path.exists(self.nome_banco):
            os.remove(self.nome_banco)
        self.banco = Banco(self.nome_banco)
        self.banco.criar_tabelas_usuarios()
        self.banco.criar_tabelas_comportamentos()
        self.banco.criar_tabelas_registros()
        usuario = Usuario("Pessoa Teste", "pessoa@teste.com", "senha1234")
        self.banco.cadastrar_usuario(usuario)
        self.id_usuario = self.banco.consultar_usuario_email("pessoa@teste.com")[0]
        comportamento = Comportamento(self.id_usuario, "Álcool", "Substâncias", date.today().strftime("%d/%m/%Y"), None)
        self.banco.cadastrar_comportamento(comportamento)

    def tearDown(self):
        if os.path.exists(self.nome_banco):
            os.remove(self.nome_banco)

    def test_salvar_e_atualizar_registro_no_mesmo_dia(self):
        hoje = date.today().strftime("%d/%m/%Y")
        self.banco.cadastrar_registro(Registro(self.id_usuario, hoje, "Primeira descrição", True, 2))
        self.banco.cadastrar_registro(Registro(self.id_usuario, hoje, "Descrição atualizada", False, 0))
        registros = self.banco.listar_registros(self.id_usuario)
        self.assertEqual(len(registros), 1)
        self.assertEqual(registros[0][3], "Descrição atualizada")
        self.assertEqual(registros[0][4], 0)
        self.assertEqual(registros[0][5], 0)

    def test_contador_usa_ultima_ocorrencia(self):
        data_antiga = (date.today() - timedelta(days=4)).strftime("%d/%m/%Y")
        hoje = date.today().strftime("%d/%m/%Y")
        self.banco.cadastrar_registro(Registro(self.id_usuario, data_antiga, "Houve ocorrência", True, 1))
        self.banco.cadastrar_registro(Registro(self.id_usuario, hoje, "Não houve ocorrência", False, 0))
        periodo = self.banco.obter_periodo_desde_ultima_ocorrencia(self.id_usuario)
        self.assertEqual(periodo["dias"], 4)
        self.assertEqual(periodo["data_base"], data_antiga)


    def test_migrar_banco_antigo_preservando_registros(self):
        nome_legado = "teste_banco_legado.db"
        if os.path.exists(nome_legado):
            os.remove(nome_legado)
        import sqlite3
        conexao = sqlite3.connect(nome_legado)
        conexao.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT NOT NULL, email TEXT NOT NULL UNIQUE, senha TEXT NOT NULL)")
        conexao.execute("INSERT INTO usuarios (nome, email, senha) VALUES (?, ?, ?)", ("Legado", "legado@teste.com", "senha1234"))
        conexao.execute("CREATE TABLE registros (id INTEGER PRIMARY KEY AUTOINCREMENT, id_usuario INTEGER NOT NULL, data TEXT NOT NULL, descricao TEXT NOT NULL)")
        conexao.execute("INSERT INTO registros (id_usuario, data, descricao) VALUES (1, '26/11/2026', 'Registro anterior')")
        conexao.commit()
        conexao.close()

        try:
            Banco(nome_legado).criar_tabelas_registros()
            conexao = sqlite3.connect(nome_legado)
            registro = conexao.execute("SELECT id_usuario, data, descricao, realizou, quantidade FROM registros").fetchone()
            conexao.close()
            self.assertEqual(registro[:3], (1, "26/11/2026", "Registro anterior"))
            self.assertIsNone(registro[3])
            self.assertEqual(registro[4], 0)
        finally:
            if os.path.exists(nome_legado):
                os.remove(nome_legado)

    def test_dashboard_e_biblioteca(self):
        resumo = self.banco.obter_resumo_dashboard(self.id_usuario)
        self.assertEqual(resumo["total_registros"], 0)
        livro = {"olid": "OL123W", "titulo": "Livro de teste", "autor": "Autora", "ano": "2020", "capa_url": None, "link": "https://openlibrary.org/works/OL123W"}
        self.assertTrue(self.banco.salvar_livro(self.id_usuario, livro, "Na espera"))
        self.assertFalse(self.banco.salvar_livro(self.id_usuario, livro, "Já li"))
        livros = self.banco.listar_livros(self.id_usuario)
        self.assertEqual(len(livros), 1)
        self.banco.atualizar_status_livro(livros[0][0], self.id_usuario, "Já li")
        self.assertEqual(self.banco.listar_livros(self.id_usuario)[0][7], "Já li")


if __name__ == "__main__":
    unittest.main()
