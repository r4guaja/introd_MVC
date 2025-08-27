import tkinter as tk
from tkinter import ttk, messagebox
from controllers.livro_controller import LivroController

class LivroView:
    def __init__(self, controller):
        self.controller = controller
        self._show_livros_tela()

    @staticmethod
    def iniciar_login_banco():
        def conectar():
            db_config = {
                "dbname": db_name_entry.get(),
                "user": db_user_entry.get(),
                "password": db_password_entry.get(),
                "host": db_host_entry.get(),
                "port": db_port_entry.get()
            }
            try:
                controller = Livro_controller(db_config)
                login_win.destroy()
                LivroView(controller)
            except Exception as e:
                messagebox.showerror("Erro", f"Não foi possível conectar ao banco de dados: \n {e}")
        
        login_win = tk.Tk()
        login_win.title("Conectar ao Banco de Dados")
        login_win.geometry("350x300")

        tk.Label(login_win, text="Host:").pack(pady=2)
        db_host_entry = tk.Entry(login_win)
        db_host_entry.pack()

        tk.Label(login_win, text="Password:").pack(pady=2)
        db_password_entry = tk.Entry(login_win,show="*")
        db_password_entry.pack()

        tk.Label(login_win, text="Port:").pack(pady=2)
        db_port_entry = tk.Entry(login_win)
        db_port_entry.pack()

        tk.Label(login_win, text="User:").pack(pady=2)
        db_user_entry = tk.Entry(login_win)
        db_user_entry.pack()

        tk.Label(login_win, text="Dbname:").pack(pady=2)
        db_name_entry = tk.Entry(login_win)
        db_name_entry.pack()

        tk.Button(login_win, text="Conectar", command=conectar).pack(pady=15)
        login_win.mainloop()

        def _show_livros_tela(self):
            livros = self.controller.listar_livros()
            win = tk.TK()
            win.title("Livros cadrastrados: ")
            win.geometry("700x400")

            columns = ("id","titulo","autor","ano","isbn")
            tree = ttk. Treeview(win, columns=columns, show="headings")
            for col in columns:
                tree.headings(col, text=col.capitalize())
                tree.column(col, width=120)
            for livro in livros:
                tree.insert("", tk.END, values=(livro.id, livro.titulo, livro.autor, livro.ano, livro.isbn))
            tree.pack(expand=True, fill="both")

            win.mainloop()