class Restaurante:
    restaurantes = []
    def __init__(self, nome, categoria):
        self.nome = nome
        self.categoria = categoria
        self._ativo = False
        Restaurante.restaurantes.append(self)

    def __str__(self):
        return f'{self.nome} | {self.categoria}'

    def listar_restaurantes ():
        for restaurante in Restaurante.restaurantes:
            print (f'{restaurante.nome} | {restaurante.categoria} | {restaurante.ativo}\n')

    @property
    def ativo(self):
        return 'verdadeiro' if self._ativo else 'false'
    


restaurante_praca = Restaurante ('Praca', 'Italiana')
restaurante_pizza = Restaurante ('pizzaria', 'Fast Food')
restaurante_praca._ativo = True
restaurante_pizza._ativo = True

Restaurante.listar_restaurantes()