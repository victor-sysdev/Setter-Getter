class livro:
    def __init__(self, titulo, autor, ano_publicacao):
        self.titulo = titulo
        self.autor = autor
        self.ano_publicacao = ano_publicacao
    
    @property
    def exemplares_disponiveis(self, quantidade):
        self.quantidade = quantidade
        print(f'Exemplares disponíveis de {self.titulo}: {self.quantidade}')
        
    @exemplares_disponiveis.setter
    def exemplares_disponiveis(self, quantidade):
        if quantidade < 0:
            print(f"A quantidade de exemplares não pode ser negativa.{self.titulo} permanece com {self.quantidade} exemplares.")
        else:
            self.quantidade = quantidade

    def exibir_informacoes(self):
        return f"Título: {self.titulo}, Autor: {self.autor}, Ano de Publicação: {self.ano_publicacao}"
    

    
    
# Criando instâncias da classe livro
livro1 = livro("1984", "George Orwell", 1949)
livro2 = livro("To Kill a Mockingbird", "Harper Lee", 1960)
livro3 = livro("The Great Gatsby", "F. Scott Fitzgerald", 1925)
livro4 = livro("One Hundred Years of Solitude", "Gabriel García Márquez", 1967)

# Exibindo informações dos livros
print(livro1.exibir_informacoes())
print(livro2.exibir_informacoes())
print(livro3.exibir_informacoes())
print(livro4.exibir_informacoes())
# Definindo a quantidade de exemplares disponíveis
livro1.exemplares_disponiveis = 5
livro2.exemplares_disponiveis = 3
livro3.exemplares_disponiveis = 4
livro4.exemplares_disponiveis = 2
# Tentando definir uma quantidade negativa
livro1.exemplares_disponiveis = -2  # Deve exibir uma mensagem de erro
