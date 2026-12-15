class Restaurante:
    restaurantes = []
    def __init__(self, nome, categoria):
        self.nome = nome.title()
        self.categoria = categoria.upper()
        self._ativo = False
        Restaurante.restaurantes.append(self)

    def __str__(self):
        return f'{self.nome} | {self.categoria}'

    @classmethod
    def listar_restaurantes (cls):
        for restaurante in Restaurante.restaurantes:
            print (f'{restaurante.nome} | {restaurante.categoria} | {restaurante.ativo}\n')

    @property
    def ativo(self):
        return 'verdadeiro' if self._ativo else 'false'

    def alterar_estado (self):
        self._ativo = not self._ativo
    


restaurante_praca = Restaurante ('Praca', 'Italiana')
restaurante_pizza = Restaurante ('pizzaria', 'Fast Food')
restaurante_pizza.alterar_estado()

Restaurante.listar_restaurantes()