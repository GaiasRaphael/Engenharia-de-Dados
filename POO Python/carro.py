class Carro:
    def __init__(self, m, c, a):
        self.modelo = m
        self.cor = c
        self._ano = a

    def __str__(self):
        return f'{self.modelo} {self.cor} {self.ano}\n'

    @property
    def ano (self):
        return 'veio' if self._ano < 2010 else 'novo'

c1 = Carro ('Corolla', 'Azul', 2015)
c2 = Carro ('Fusca', 'Vermelho', 2002)

print (c1)

print (c2)