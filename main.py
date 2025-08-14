def main():
    db_config = {
    "dbname" : "introd_MVC",
    "user" : "postgres",
    "password" : "postgres",    
    "host" : "localhost",
    "port" : "5432"
    }
    

    #exemplo de uso
    livro_controller.create_livro("O Senhor dos Anéis", 1, "J.R.R. Tolkien", 1954, "978-0261102385")

if __name__ == "__main__":
    main()
    #teste
    