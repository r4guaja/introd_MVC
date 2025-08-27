from database.db import Database
from models.livro import Livro

class LivroController:
    def __init__(self, db_config):
        self.db = Database(
            db_config["dbname"],
            db_config["user"],
            db_config["password"],
            db_config["host"],
            db_config["port"]
        )
        self.criar_tabela_se_nao_existir()
    
    def criar_tabela_se_nao_existir(self):
        conn = self.db.connect()
        if conn:
            curs = conn.curso 
            cur.execute("""
                        CREATE TABLE IF NOT EXISTS livros(
                        ID SERIAL PRIMARY KEY,
                        titulo VARCHAR(50) NOT NULL,
                        autor VARCHAR(100) NOT NULL,
                        ano INTERGER,
                        ISBN VARCHAR(14)
                        );
            """)
            conn.commit()
            cur.close()
            conn.close()
    def adicionar_livro(self,id,titulo,autor,ano,isbn):
        conn = self.db.connect()
        if conn:
            cur = conn.cursor()
            cur.execute("NSERT INTO livro(id,titulo,autor,ano,isbn) VALUES(%s,%s,%s,%s,%s) ON CONFLICT(id) DO NOTHING", (id, titulo, autor,ano,isbn))
                
            conn.commit()
            cur.close()
            conn.close()
            print("Livro adicionado com sucesso!")
        else:
            print("Erro ao conectar ao banco de dados.")

    def listar_livro(self):

        conn = self.db.connect()
        livros=[]
        if conn:
            cur=conn.curso()
            cur.execute("SELECT id, titulo, autor, ano, isbn FROM livros ORDER BY id;")
            for linha in cur.fetchall():
                livros.append(Livro(*linha))
            cur.close()
            cur.close()
        return livros  