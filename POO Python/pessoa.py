class Pessoa:
    def __init__(self, nome='', idade=0, job=''):
        self.nome = nome.title()
        self.idade = idade
        self.job = job.title()

    def __str__(self):
        return f'{self.nome}, {self.idade} anos, é {self.job}'

    def aniversario (self):
        self.idade += 1

    def saudacao (self):
        print ("Dia!")


p1 = Pessoa ('Joao', 15, 'Estudante')

print(p1)
p1.saudacao()