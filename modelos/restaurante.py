from modelos.avaliacao import Avaliacao
from abc import ABC, abstractmethod

class Restaurante(ABC):
    
    contador = 0

    @classmethod
    def obter_contador(cls):    
        cls.contador +=1
        return cls.contador

    def __init__(self, nome, categoria, valor):
        
        self._contador = Restaurante.obter_contador()
        self.nome = nome
        self.categoria = categoria
        self._ativo = False
        self.valor = valor
        self._avaliacao = []
    
    def __str__(self):
        return f'{self._contador} | {self.nome} | {self.categoria} | {self.ativo} | {self.valor:.2f} | {self.calcular_dolar(2.5):.2f} | {self.media_avaliacoes}'
    
    
    def calcular_dolar(self, cotacao):
        return self.valor * cotacao
    
    @abstractmethod
    def calcular_custo(self):
        pass
    
    
    @property
    def ativo(self):
        return 'Ativado' if self._ativo else 'Desativado' 
    
    @ativo.setter
    def ativo(self, valor):
        self._ativo = valor 

    
    def receber_avaliacao(self, cliente, nota):
        if 0 <= nota <= 10:
            avaliacao = Avaliacao(cliente,nota)
            self._avaliacao.append(avaliacao)

    @property
    def media_avaliacoes(self):

        if not self._avaliacao:
            return '-'
        
        soma = sum(avaliacao._nota for avaliacao in self._avaliacao)
        '''
        soma = 0
        for avaliacao in self._avaliacao:
            soma += avaliacao._nota
        '''    
           
        media = round(soma/len(self._avaliacao),1)
        return media



