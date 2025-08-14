class livro:
    def __init__(self, titulo, id, titulo,autor,ano,isbn):
        self.id = id
        self.titulo = titulo
        self.autor = autor
        self.ano = ano
        self.isbn = isbn
    
    def __str__(self):
        return f"Livro(id: {self.id}, Titulo: {self.titulo}, Autor: {self.autor}, Ano: {self.ano}, ISBN: {self.isbn})"