from modelos.restaurante import Restaurante

class RestauranteProprio(Restaurante):
    
    def __init__(self, nome, categoria, valor, custo_obra):
        
        super().__init__(nome, categoria, valor)
        
        self.custo_obra = custo_obra
    
    def __str__(self):
        return f'{self._contador} | {self.nome} | {self.categoria} | {self.ativo} | {self.valor:.2f} | {self.calcular_dolar(2.5):.2f} | {self.media_avaliacoes} | {self.calcular_custo():.2f}'
    
    
    def calcular_custo(self):
        return self.custo_obra


