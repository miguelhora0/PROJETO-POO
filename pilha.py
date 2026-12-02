"""Implementa uma pilha encadeada para armazenar o histórico."""

from erros import HistoricoVazioError

class No:
    """Representa um elemento da pilha."""

    def __init__(self, carga, prox: "No" = None):
        """Inicializa um nó com seu conteúdo e próximo elemento."""

        self._url = carga
        self._proximo = prox

class Pilha:
    """Implementa a estrutura de dados LIFO."""

    def __init__(self):
        """Inicializa uma pilha vazia."""

        self._topo = None
        self._tamanho = 0

    def empilhar(self, texto: str):
        """Adiciona um elemento ao topo da pilha."""

        url = No(texto)

        if self._topo is not None:
            url._proximo = self._topo
        
        self._topo = url
        self._tamanho += 1
            

    def desempilhar(self):
        """Remove e retorna o elemento do topo."""

        if self._topo is None:
            raise HistoricoVazioError()

        novo_home = self._topo
        self._topo = self._topo._proximo
        self._tamanho -= 1

        return novo_home._url

    def esta_vazia(self):
        """Verifica se a pilha está vazia."""

        return self._topo is None

    def listar(self):
        """Retorna os elementos armazenados na pilha."""
        
        if self._topo is None:
            return []

        urls = []
        atual = self._topo

        while atual is not None:
            urls.append(atual._url)
            atual = atual._proximo

        return urls[::-1]
