class produto:
    def __init__(self, nome, preco, quantidade= 0):
        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade
        
    def adicionar_estoque(self, valor):
        self.quantidade += valor
        print(f'Foram adicionaados {valor} unidades de {self.nome} Estoque atual: {self.quantidade}')
        
    def remover_estoque(self, valor):
        if valor > self.quantidade:
            print(f'Não é possível remover {valor} unidades de {self.nome}. Estoque atual: {self.quantidade}')
        else:
            self.quantidade -= valor
            print(f'Foram removidas {valor} unidades de {self.nome}. Estoque atual: {self.quantidade}')
    def valor_total_estoque(self):
        total = self.preco * self.quantidade
        print(f'Valor total do estoque de {self.nome}: R${total:.2f}')
    def exibir_dados(self):
        return f'Nome: {self.nome} | Preço: R${self.preco:.2f} | Quantidade: {self.quantidade}'

# criando produtos
p1 = produto('Caneta', 1.50, 100)
p2 = produto('Caderno', 15.00, 50)
p3 = produto('Mochila', 120.00)
p4 = produto('Lápis', 0.50, 200)
p5 = produto('Borracha', 0.80, 150)
p6 = produto('Apontador', 2.00, 75)
p7 = produto('Régua', 3.00, 60)
p8 = produto('Estojo', 25.00, 40)

# Usando métodos

p1.exibir_dados()
p2.exibir_dados()
p3.exibir_dados()
p4.exibir_dados()
p5.exibir_dados()
p6.exibir_dados()
p7.exibir_dados()
p8.exibir_dados()

p1.adicionar_estoque(50)
p2.remover_estoque(10)
p3.adicionar_estoque(20)
p4.remover_estoque(250)  # Tentativa de remover mais do que o estoque
p5.adicionar_estoque(30)
p6.remover_estoque(5)
p7.adicionar_estoque(15)
p8.remover_estoque(10)

# Exibindo valor total do estoque

print(f'Valor total do estoque de {p1.nome}: R${p1.valor_total_estoque():.2f}')
print(f'Valor total do estoque de {p2.nome}: R${p2.valor_total_estoque():.2f}')
print(f'Valor total do estoque de {p3.nome}: R${p3.valor_total_estoque():.2f}')
print(f'Valor total do estoque de {p4.nome}: R${p4.valor_total_estoque():.2f}')
print(f'Valor total do estoque de {p5.nome}: R${p5.valor_total_estoque():.2f}')
print(f'Valor total do estoque de {p6.nome}: R${p6.valor_total_estoque():.2f}')
print(f'Valor total do estoque de {p7.nome}: R${p7.valor_total_estoque():.2f}')
print(f'Valor total do estoque de {p8.nome}: R${p8.valor_total_estoque():.2f}')

