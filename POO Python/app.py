from restaurante import Restaurante

rest_praca = Restaurante('praca', 'Gourmet')
rest_mexicano = Restaurante('Mex Tex', 'Mexicana')
rest_japones = Restaurante('Japa', 'Japonesa')
rest_mexicano.receber_avaliacao('Gui', 9)
rest_mexicano.receber_avaliacao('Bi', 6)
rest_mexicano.receber_avaliacao('Jo', 7)
rest_mexicano.receber_avaliacao('Pa', 4)

rest_mexicano.alterar_estado()
def main():
    Restaurante.listar_restaurantes()

if __name__ == '__main__':
    main()