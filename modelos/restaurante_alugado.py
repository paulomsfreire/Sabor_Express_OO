from modelos.restaurante import Restaurante

class RestauranteAlugado(Restaurante):
    
    def __init__(self, nome, categoria, valor, aluguel, iptu):
        
        super().__init__(nome, categoria, valor)
        
        self.aluguel = aluguel
        self.iptu = iptu
    
    def __str__(self):
        return f'{self._contador} | {self.nome} | {self.categoria} | {self.ativo} | {self.valor:.2f} | {self.calcular_dolar(2.5):.2f} | {self.media_avaliacoes} | {self.calcular_custo():.2f}'
    
    
    def calcular_custo(self):
        return (self.aluguel + self.iptu)


