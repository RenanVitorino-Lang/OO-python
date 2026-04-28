from modelos.restaurante import Restaurante
from modelos.cardapio.bebida import Bebida
from modelos.cardapio.prato import Prato

restaurante_Vitorino = Restaurante('Vitoino', 'Italiano')
bebida_suco = Bebida('Suco de Abacaxi', 5.0,'grande')
bebida_suco.aplicar_desconto()
prato_paozinho = Prato('Paozinho',2.00,'O melhor pão da cidade')
prato_paozinho.aplicar_desconto()
restaurante_Vitorino.adicionar_no_cardapio(bebida_suco)
restaurante_Vitorino.adicionar_no_cardapio(prato_paozinho)

def main():
    restaurante_Vitorino.exibir_cardapio

if __name__ == '__main__':
    main()

