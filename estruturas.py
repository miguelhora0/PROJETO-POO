"""Implementa estruturas de árvore para organizar páginas e sites."""

from erros import LimiteDeLinksError

class Pagina:
    """Representa uma página com até dois links filhos."""

    def __init__(self, nome, arquivo_txt=None):
        """Inicializa uma página e suas referências."""

        self._nome = nome
        self._esquerda = None
        self._direita = None
        self._arquivo_txt = arquivo_txt

    @property
    def nome(self):
        """Retorna o nome da página."""

        return self._nome

    def buscar_filho(self, nome):
        """Procura um filho pelo nome."""

        if self._esquerda and self._esquerda._nome == nome:
            return self._esquerda
        elif self._direita and self._direita._nome == nome:
            return self._direita
        return None

    def adicionar_filho(self, nome, arquivo_txt=None):
        """Adiciona um novo filho à página."""

        filho_existente = self.buscar_filho(nome)
        
        if filho_existente:
            return filho_existente

        if self._esquerda is None:
            novo_filho = Pagina(nome, arquivo_txt)
            self._esquerda = novo_filho
            return self._esquerda

        if self._direita is None:
            novo_filho = Pagina(nome, arquivo_txt)
            self._direita = novo_filho
            return self._direita
        else:
            raise LimiteDeLinksError("Quantidade de links máxima: 2. Não pode mais adicionar links")

    def listar_links(self):
        """Retorna os links internos disponíveis."""

        links = []
        if self._esquerda is not None:
            links.append("/" + self._esquerda._nome)
        if self._direita is not None:
            links.append("/" + self._direita._nome)
        return links
        
class Site:
    """Representa um site organizado em uma árvore binária."""

    def __init__(self, dominio):
        """Inicializa o site e sua página raiz."""

        self._dominio = dominio
        self._raiz = Pagina(dominio)
    
    def buscar(self, caminho):
        """Procura uma página pelo caminho informado."""

        atual = self._raiz
        for nome in caminho:
            filho = atual.buscar_filho(nome)
            if filho is None:
                return None
            atual = filho
        return atual
    
    def adicionar(self, caminho):
        """Adiciona páginas à árvore do site."""
        
        atual = self._raiz
        for nome in caminho:
            filho = atual.buscar_filho(nome)
            if filho is None:
                filho = atual.adicionar_filho(nome)
            atual = filho
        return atual