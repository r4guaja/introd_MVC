from database.db import Database
from view.livro_view import livroView
class livroController:
    def __init__(self_ db_config):
        self.db = Database(
            db_config["dbname"],
            db_config["user"],
            db_config["password"],
            db_config["host"],
            db_config["port"]
        )
        self.criar_tabela_se_nao_existir()
        self.view = livroView()

    def criar_tabela_se_nao_existir(self):
        conn = self.db.connect()
        if conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS livros (
                    id SERIAL PRIMARY KEY,
                    titulo VARCHAR(255) NOT NULL,
                    autor VARCHAR(255) NOT NULL,
                    ano INT NOT NULL,
                    isbn VARCHAR(20) NOT NULL
                )
            """)
            conn.commit()
            cursor.close()
            conn.close()

    def adicionar_livro(self, titulo, autor, ano, isbn):
        conn = self.db.connect()
        if conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO livros (titulo, autor, ano, isbn)
                VALUES (%s, %s, %s, %s)
            """, )
            conn.commit()
            cursor.close()
            conn.close()
            print("Livro adicionado com sucesso!")
        else:
            print("Erro ao conectar ao banco de dados.")

    def listar_livros(self,livros):
        self.view.mostrar_livros(livros)