
class Livro:
    def __init__(self, id, titulo, autor):
        self.id = id
        self.titulo = titulo
        self.autor = autor

    def __str__(self):
        return f"ID: {self.id}, Título: {self.titulo}, Autor: {self.autor}"



class Biblioteca:
    def __init__(self):
        self.livros = {}  # chave: id | valor: objeto Livro

    # Inserir livro
    def adicionar_livro(self, livro):
        self.livros[livro.id] = livro

    # Buscar livro por ID
    def buscar_livro(self, id):
        if id in self.livros:
            return self.livros[id]
        else:
            return None


biblioteca = Biblioteca()


biblioteca.adicionar_livro(Livro(101, "Dom Casmurro", "Machado de Assis"))
biblioteca.adicionar_livro(Livro(102, "1984", "George Orwell"))


id_busca = 102
livro = biblioteca.buscar_livro(id_busca)

if livro:
    print("Livro encontrado:")
    print(livro)
else:
    print("Livro não encontrado")