# banco.py
# Este arquivo implementa a classe Banco, que gerencia a conexão com o banco de dados SQLite e a criação de tabelas.

import sqlite3

# Classe do Banco de dados ---------------------------------------------------------------------------------------------------------------------
class Banco:
    def __init__(self, nome_banco='ari_banco.db'):
        """Inicializa a classe Banco com o nome do banco de dados."""
        self.nome_banco = nome_banco

    def conectar(self):
        """Estabelece uma conexão com o banco de dados SQLite."""
        try:
            conexao = sqlite3.connect(self.nome_banco)
            conexao.execute ("PRAGMA foreign_keys = ON")
            return conexao
        
        except sqlite3.Error as e:
            print(f"Erro ao conectar ao banco de dados: {e}")
            return None
        
# Criando as tabelas - Usuários e Comportamentos ----------------------------------------------------------------------------------------------
    def criar_tabelas_usuarios(self):
        """Cria a tabela de usuários no banco de dados."""
        conexao = self.conectar()

        if conexao:
            cursor = conexao.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS usuarios (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nome TEXT NOT NULL,
                    email TEXT NOT NULL UNIQUE,
                    senha TEXT NOT NULL ) ''')
            conexao.commit()
            conexao.close()

    def criar_tabelas_comportamentos(self):
        """Cria a tabela de comportamentos no banco de dados."""
        conexao = self.conectar()

        if conexao:
            cursor = conexao.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS comportamentos (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    id_usuario INTEGER NOT NULL UNIQUE,
                    nome TEXT NOT NULL,
                    categoria TEXT NOT NULL,
                    data_inicio TEXT NOT NULL,
                    apelido TEXT,
                    FOREIGN KEY (id_usuario)
                    REFERENCES usuarios(id)
                    ON DELETE CASCADE ) ''')
            conexao.commit()
            conexao.close()

    def criar_tabelas_registros(self):
        """Cria a tabela de registros e atualiza bancos antigos sem apagar dados."""
        conexao = self.conectar()
        if conexao:
            cursor = conexao.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS registros (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    id_usuario INTEGER NOT NULL,
                    data TEXT NOT NULL,
                    descricao TEXT NOT NULL,
                    realizou INTEGER,
                    quantidade INTEGER NOT NULL DEFAULT 0,
                    FOREIGN KEY (id_usuario) REFERENCES usuarios(id) ON DELETE CASCADE
                )
            ''')

            colunas = [coluna[1] for coluna in cursor.execute("PRAGMA table_info(registros)").fetchall()]
            if "realizou" not in colunas:
                cursor.execute("ALTER TABLE registros ADD COLUMN realizou INTEGER")
            if "quantidade" not in colunas:
                cursor.execute("ALTER TABLE registros ADD COLUMN quantidade INTEGER NOT NULL DEFAULT 0")

            cursor.execute('''
                CREATE TABLE IF NOT EXISTS biblioteca_livros (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    id_usuario INTEGER NOT NULL,
                    olid TEXT NOT NULL,
                    titulo TEXT NOT NULL,
                    autor TEXT,
                    ano TEXT,
                    capa_url TEXT,
                    link TEXT NOT NULL,
                    status TEXT NOT NULL DEFAULT 'Na espera',
                    UNIQUE(id_usuario, olid),
                    FOREIGN KEY (id_usuario) REFERENCES usuarios(id) ON DELETE CASCADE
                )
            ''')

            conexao.commit()
            conexao.close()


    def email_existe(self, email):
        """Verifica se um email já existe na tabela de usuários."""
        conexao = self.conectar()

        if conexao:
            cursor = conexao.cursor()
            cursor.execute("SELECT * FROM usuarios WHERE email = ?", (email,) )
           # Em linguagem SQL, seleciona todos os registros da tabela usuário onde o email for igual ao parametro fornecido.

            resultado = cursor.fetchone()
            conexao.close()
            return resultado is not None
        return False

# CRUD de Usuário - criação  ------------------------------------------------------------------------------------------------------------
# Aqui começamos o CRUD de usuários, com a função de criar e gerenciar um usuário no banco de dados.
    
    def cadastrar_usuario(self, usuario):
        """Cadastra um novo usuário no banco de dados."""
        usuario.validar_usuario()  # Valida os dados do usuário antes de cadastrá-lo

        if self.email_existe(usuario.email):
            raise ValueError("Este email já está cadastrado no sistema.")

        conexao = self.conectar() # Estabelece a conexão com o banco de dados.
        cursor = conexao.cursor() # Cria um cursor para executar comandos SQL.
        cursor.execute("INSERT INTO usuarios (nome, email, senha) VALUES (?, ?, ?)", (usuario.nome, usuario.email, usuario.senha) )
        # Executa o comando SQL para inserir um novo usuário na tabela de usuários.
        
        conexao.commit() # Salva as alterações no banco de dados.
        conexao.close() # Fecha a conexão com o banco de dados.
        return True  # Retorna True para indicar que o usuário foi cadastrado com sucesso.

    def consultar_usuario_id(self, id_usuario):
        """Consulta um usuário no banco de dados pelo ID."""
        conexao = self.conectar()

        if conexao:
            cursor = conexao.cursor()
            cursor.execute("SELECT * FROM usuarios WHERE id = ?", (id_usuario,) )
            resultado = cursor.fetchone()
            conexao.close()
            return resultado
        return None
    
    def consultar_usuario(self, id_usuario):
        """Mantém compatibilidade com testes e chamadas antigas pelo ID."""
        return self.consultar_usuario_id(id_usuario)

    def consultar_usuario_email(self, email):
        conexao = self.conectar()

        if conexao:
            cursor = conexao.cursor()
            cursor.execute( "SELECT * FROM usuarios WHERE email = ?", (email,) )

            usuario = cursor.fetchone()
            conexao.close()
            return usuario
        return None

    def atualizar_usuario(self, id_usuario, usuario):
        """Atualiza os dados de um usuário no banco de dados pelo id."""
        usuario.validar_usuario()  # Valida os dados do usuário antes de atualizá-lo
        usuario_atual = self.consultar_usuario_id(id_usuario) # Consulta o usuário atual no banco de dados pelo ID fornecido.
       
        if usuario_atual is None:
                 raise ValueError("Usuário não encontrado.")
        
        if usuario.email != usuario_atual[2] and self.email_existe(usuario.email):
            raise ValueError("Este email já está cadastrado no sistema.")
        # este trecho verifica se o email do usuário que está sendo atualizado é diferente do email atual no banco de dados.
        
        conexao = self.conectar()

        if conexao:
            cursor = conexao.cursor()
            cursor.execute("UPDATE usuarios SET nome = ?, email = ?, senha = ? WHERE id = ?", (usuario.nome, usuario.email, usuario.senha, id_usuario) )

            conexao.commit()
            conexao.close()
            return True  # Retorna True para indicar que o usuário foi atualizado com sucesso.
        return False  # Retorna False se a conexão com o banco de dados falhar.

    def deletar_usuario(self, id_usuario):
        """Deleta um usuário do banco de dados pelo ID."""
        usuario_atual = self.consultar_usuario_id(id_usuario)

        if usuario_atual is None:
            raise ValueError("Usuário não encontrado.")
        
        conexao = self.conectar()

        if conexao:
            cursor = conexao.cursor()
            cursor.execute("DELETE FROM usuarios WHERE id = ?", (id_usuario,) )

            conexao.commit()
            conexao.close()
            return True  # Retorna True para indicar que o usuário foi deletado com sucesso.
        return False  # Retorna False se a conexão com o banco de dados falhar.

# CRUD de Usuários - Autentificação -------------------------------------------------------------------------------------------------------------
    def autenticar_usuario(self, email, senha):
        """Confere email e senha do usuário no banco de dados e devolve os dados se estiverem corretos."""
        usuario = self.consultar_usuario_email(email)

        if usuario is None:
            raise ValueError("Usuário não encontrado.")
        
        if usuario[3] != senha:
            raise ValueError("Senha incorreta.")
    
        return usuario  # Retorna os dados do usuário se a autenticação for bem-sucedida.

# CRUD de Usuários - Listagem -----------------------------------------------------------------------------------------------------------
    def listar_usuarios(self):
        """Lista os usuários cadastrados no banco de dados."""
        conexao = self.conectar()

        if conexao:
            cursor = conexao.cursor()
            cursor.execute( "SELECT id, nome, email FROM usuarios")

            usuarios = cursor.fetchall()
            conexao.close()
            return usuarios
        return []

# CRUD de Comportamentos - Criação -----------------------------------------------------------------------------------------------------
    def cadastrar_comportamento(self, comportamento):
        """Cadastra um comportamento no banco de dados."""
        comportamento.validar_comportamento()
        conexao = self.conectar()

        if conexao:
            cursor = conexao.cursor()
            cursor.execute("SELECT id FROM comportamentos WHERE id_usuario = ?", (comportamento.id_usuario,) )
            resultado = cursor.fetchone()
            # Verifica se o usuário já possui um comportamento cadastrado.

            if resultado:
                conexao.close()
                raise ValueError("Este usuário já possui um comportamento cadastrado.")
         # Verifica se o usuário já possui um comportamento cadastrado.
         
            cursor.execute("INSERT INTO comportamentos (id_usuario, nome, categoria, data_inicio, apelido) VALUES (?, ?, ?, ?, ?)", (comportamento.id_usuario,comportamento.nome, 
            comportamento.categoria, comportamento.data_inicio, comportamento.apelido) )
            # Insere os dados do comportamento no banco.

            conexao.commit()
            conexao.close()
            return True
        return False

    def consultar_comportamento(self, id_usuario):
        """Consulta o comportamento cadastrado por um usuário."""

        conexao = self.conectar()

        if conexao:
            cursor = conexao.cursor()
            cursor.execute("SELECT * FROM comportamentos WHERE id_usuario = ?", (id_usuario,) )

            resultado = cursor.fetchone()
            conexao.close()
            return resultado
        return None

    def atualizar_comportamento(self, id_usuario, comportamento):
        """Atualiza os dados do comportamento cadastrado pelo usuário."""

        comportamento.validar_comportamento()
        comportamento_atual = self.consultar_comportamento(id_usuario)
         # Valida as informações e consulta se o usuário possui um comportamento cadastrado antes de atualizar

        if comportamento_atual is None:
            raise ValueError("Comportamento não encontrado.")

        conexao = self.conectar()

        if conexao:
            cursor = conexao.cursor()
            cursor.execute('''UPDATE comportamentos SET nome = ?, categoria = ?, data_inicio = ?, apelido = ? WHERE id_usuario = ? ''', ( comportamento.nome,
            comportamento.categoria, comportamento.data_inicio, comportamento.apelido, id_usuario ) )

            conexao.commit()
            conexao.close()
            return True
        return False

    def deletar_comportamento(self, id_usuario):
        """Deleta o comportamento cadastrado pelo usuário."""

        comportamento_atual = self.consultar_comportamento(id_usuario)

        if comportamento_atual is None:
            raise ValueError("Comportamento não encontrado.")
            
        conexao = self.conectar()

        if conexao:
            cursor = conexao.cursor()
            cursor.execute("DELETE FROM comportamentos WHERE id_usuario = ?", (id_usuario,) )
            # Exclui o comportamento associado ao ID do usuário.
            
            conexao.commit()
            conexao.close()
            return True
        return False        

# RF03 - CRUD de Registros diários -----------------------------------------------
    def consultar_registro_data(self, id_usuario, data):
        """Consulta se o usuário já possui registro na data informada."""
        conexao = self.conectar()
        if conexao:
            cursor = conexao.cursor()
            cursor.execute("SELECT id, id_usuario, data, descricao, realizou, quantidade FROM registros WHERE id_usuario = ? AND data = ? ORDER BY id DESC LIMIT 1", (id_usuario, data))
            resultado = cursor.fetchone()
            conexao.close()
            return resultado
        return None

    def cadastrar_registro(self, registro):
        """Insere um registro ou atualiza o existente para o mesmo dia."""
        registro.validar_registro()
        conexao = self.conectar()
        if conexao:
            cursor = conexao.cursor()
            existente = cursor.execute(
                "SELECT id FROM registros WHERE id_usuario = ? AND data = ? ORDER BY id DESC LIMIT 1",
                (registro.id_usuario, registro.data)
            ).fetchone()

            if existente:
                cursor.execute('''
                    UPDATE registros
                    SET descricao = ?, realizou = ?, quantidade = ?
                    WHERE id = ?
                ''', (registro.descricao, int(registro.realizou), registro.quantidade, existente[0]))
            else:
                cursor.execute('''
                    INSERT INTO registros (id_usuario, data, descricao, realizou, quantidade)
                    VALUES (?, ?, ?, ?, ?)
                ''', (registro.id_usuario, registro.data, registro.descricao, int(registro.realizou), registro.quantidade))

            conexao.commit()
            conexao.close()
            return True
        return False

    def listar_registros(self, id_usuario):
        """Lista registros em ordem cronológica decrescente."""
        conexao = self.conectar()
        if conexao:
            cursor = conexao.cursor()
            cursor.execute('''
                SELECT id, id_usuario, data, descricao, realizou, quantidade
                FROM registros
                WHERE id_usuario = ?
                ORDER BY substr(data, 7, 4) || substr(data, 4, 2) || substr(data, 1, 2) DESC
            ''', (id_usuario,))
            registros = cursor.fetchall()
            conexao.close()
            return registros
        return []

    def deletar_registro(self, id_registro, id_usuario):
        """Exclui um registro pertencente ao usuário."""
        conexao = self.conectar()
        if conexao:
            cursor = conexao.cursor()
            cursor.execute("DELETE FROM registros WHERE id = ? AND id_usuario = ?", (id_registro, id_usuario))
            conexao.commit()
            excluido = cursor.rowcount > 0
            conexao.close()
            return excluido
        return False

    def obter_periodo_desde_ultima_ocorrencia(self, id_usuario):
        """Calcula os dias desde a última ocorrência; sem ocorrências, usa o início do acompanhamento."""
        from datetime import datetime, date
        comportamento = self.consultar_comportamento(id_usuario)
        if not comportamento:
            return None

        conexao = self.conectar()
        registros = []
        if conexao:
            cursor = conexao.cursor()
            cursor.execute("SELECT data FROM registros WHERE id_usuario = ? AND realizou = 1", (id_usuario,))
            registros = cursor.fetchall()
            conexao.close()

        if registros:
            datas = [datetime.strptime(item[0], "%d/%m/%Y").date() for item in registros]
            data_base = max(datas)
            origem = "Última ocorrência informada"
        else:
            data_base = datetime.strptime(comportamento[4], "%d/%m/%Y").date()
            origem = "Início do acompanhamento"

        dias = max((date.today() - data_base).days, 0)
        return {"dias": dias, "data_base": data_base.strftime("%d/%m/%Y"), "origem": origem}

    def obter_resumo_dashboard(self, id_usuario):
        """Reúne as informações necessárias para o painel de acompanhamento."""
        comportamento = self.consultar_comportamento(id_usuario)
        if not comportamento:
            return None

        registros = self.listar_registros(id_usuario)
        total_ocorrencias = sum(int(registro[5] or 0) for registro in registros if int(registro[4] or 0) == 1)
        periodo = self.obter_periodo_desde_ultima_ocorrencia(id_usuario)
        ultima_ocorrencia = None
        ocorrencias = [registro for registro in registros if int(registro[4] or 0) == 1]
        if ocorrencias:
            ultima_ocorrencia = ocorrencias[0][2]

        return {
            "comportamento": comportamento,
            "total_registros": len(registros),
            "total_ocorrencias": total_ocorrencias,
            "ultima_ocorrencia": ultima_ocorrencia,
            "periodo": periodo,
            "registros": registros
        }

# RF09 - Biblioteca pessoal de livros -------------------------------------------------------
    def salvar_livro(self, id_usuario, livro, status="Na espera"):
        """Adiciona um livro da Open Library à biblioteca pessoal do usuário."""
        conexao = self.conectar()
        if conexao:
            cursor = conexao.cursor()
            cursor.execute('''
                INSERT OR IGNORE INTO biblioteca_livros
                (id_usuario, olid, titulo, autor, ano, capa_url, link, status)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (id_usuario, livro["olid"], livro["titulo"], livro.get("autor"),
                  livro.get("ano"), livro.get("capa_url"), livro["link"], status))
            inserido = cursor.rowcount > 0
            conexao.commit()
            conexao.close()
            return inserido
        return False

    def listar_livros(self, id_usuario):
        """Lista os livros salvos pelo usuário."""
        conexao = self.conectar()
        if conexao:
            cursor = conexao.cursor()
            cursor.execute('''
                SELECT id, olid, titulo, autor, ano, capa_url, link, status
                FROM biblioteca_livros WHERE id_usuario = ? ORDER BY titulo COLLATE NOCASE
            ''', (id_usuario,))
            livros = cursor.fetchall()
            conexao.close()
            return livros
        return []

    def atualizar_status_livro(self, id_livro, id_usuario, status):
        """Atualiza o status de leitura de um livro do próprio usuário."""
        conexao = self.conectar()
        if conexao:
            cursor = conexao.cursor()
            cursor.execute("UPDATE biblioteca_livros SET status = ? WHERE id = ? AND id_usuario = ?", (status, id_livro, id_usuario))
            conexao.commit()
            atualizado = cursor.rowcount > 0
            conexao.close()
            return atualizado
        return False

    def deletar_livro(self, id_livro, id_usuario):
        """Remove um livro da biblioteca pessoal."""
        conexao = self.conectar()
        if conexao:
            cursor = conexao.cursor()
            cursor.execute("DELETE FROM biblioteca_livros WHERE id = ? AND id_usuario = ?", (id_livro, id_usuario))
            conexao.commit()
            removido = cursor.rowcount > 0
            conexao.close()
            return removido
        return False
