class Carro:
    def __init__(self, m, c, a):
        self.modelo = m
        self.cor = c
        self.ano = a

    def __str__(self):
        return f'{self.modelo} {self.cor} de {self.ano}\n'

c1 = Carro ('Corolla', 'Azul', '2015')

print (c1)