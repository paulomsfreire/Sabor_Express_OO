
from modelos.restaurante import Restaurante
from modelos.restaurante_proprio import RestauranteProprio
from modelos.restaurante_alugado import RestauranteAlugado

def main():
    #restaurante_praca = Restaurante('Praça','Gourmet',100.00)

    '''
    restaurante_praca.nome = 'Praça'
    print(restaurante_praca.nome)
    restaurante_praca.categoria = 'Gourmet'

    print(restaurante_praca._ativo)
    print(restaurante_praca.ativo)

    restaurante_praca._ativo = True
    print(restaurante_praca._ativo)
    print(restaurante_praca.ativo)

    restaurante_praca.ativo = False
    print(restaurante_praca._ativo)
    print(restaurante_praca.ativo)
    '''

    '''
    restaurante_pizza = Restaurante('Peixoto','Italiana',200.00)

    restaurante_praca.receber_avaliacao('Paulo',10)
    restaurante_praca.receber_avaliacao('Márcio',8) 
    restaurante_praca.receber_avaliacao('Márcio',12) 

    '''

    restaurante_alfa = RestauranteProprio('Copa','Italiana',200.00,1000.00)
    restaurante_beta = RestauranteAlugado('Barra','Mexicana',200.00,1000.00,2000.00)

    restaurante_beta.receber_avaliacao('Paulo',10)
    restaurante_beta.receber_avaliacao('Márcio',8) 
    restaurante_beta.receber_avaliacao('Márcio',12) 

    restaurantes = []
    #restaurantes.append(restaurante_praca)
    #restaurantes.append(restaurante_pizza)
    restaurantes.append(restaurante_alfa)
    restaurantes.append(restaurante_beta)

    #print(f'{restaurantes[0]}')


    for restaurante in restaurantes:
        print(f'{restaurante}')

    '''
    print(restaurante_praca.nome)
    print(dir(restaurante_praca))
    print(vars(restaurante_praca))
    print(restaurante_praca.ativo)
    '''

    #print(vars(restaurante_pizza))
    #print(restaurante_pizza)

    
       


if __name__ == '__main__':
    main()


