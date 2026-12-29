from avaliacao import Avaliacao

class Restaurante:
    """Classe Restaurante e suas características"""

    restaurantes = []
    
    def __init__(self, nome, categoria):
        self.nome = nome.title()
        self.categoria = categoria.upper()
        self._ativo = False
        self._avaliacao = []
        Restaurante.restaurantes.append(self)

    def __str__(self):
        return f'{self.nome} | {self.categoria}'

    @classmethod
    def listar_restaurantes (cls):
        for restaurante in Restaurante.restaurantes:
            print (f'{restaurante.nome} | {restaurante.categoria} | {restaurante.ativo} | {restaurante.media_avaliacao}\n')

    @property
    def ativo(self):
        return 'verdadeiro' if self._ativo else 'false'

    def alterar_estado (self):
        self._ativo = not self._ativo

    def receber_avaliacao(self, cliente, nota):
        if 0 < nota <= 5:
            avaliacao = Avaliacao(cliente,nota)
            self._avaliacao.append(avaliacao)

    @property
    def media_avaliacao(self):
        if not self._avaliacao:
            return 'Sem avaliacoes'
        soma = 0
        for i in self._avaliacao:
            soma += i._nota
        media = round (soma / len(self._avaliacao), 1)
        return media


restaurante_praca = Restaurante ('Praca', 'Italiana')
restaurante_pizza = Restaurante ('pizzaria', 'Fast Food')
restaurante_pizza.alterar_estado()

Restaurante.listar_restaurantes()