"""Gerencia a validação, o cadastro e a busca de páginas."""

from __future__ import annotations
import os
from erros import NavegadorError, PaginaNaoEncontradaError, UrlInvalidaError
from estruturas import Site

class ValidadorUrl:
    """Valida e separa os componentes de uma URL."""

    def separar_partes(self, url: str) -> tuple[str, list[str]]:

        """Separa o domínio e o caminho de uma URL."""

        if not (isinstance(url, str) and url):
            raise UrlInvalidaError("Digite uma URL.")

        url = self._remover_protocolo(url)

        if self._formato_valido(url):

            partes = url.split("/")
            dominio, caminho = partes[0], partes[1:]

            url_separada = (dominio.lower(), caminho)

            return url_separada
        
        else:
            raise UrlInvalidaError()

        
        
    def _formato_valido(self, url: str) -> bool:

        """Verifica se o formato da URL é válido."""

        partes = url.split("/")
        dominio, caminho = partes[0], partes[1:]
        rotulos = dominio.split(".")

        if (
            "" in caminho
            or "" in rotulos
            or len(rotulos) < 2
        ):
            return False

        if (
            any((item.endswith(("-", "_")) or item.startswith(("-", "_"))) for item in caminho)
            or any((item.endswith(("-", "_")) or item.startswith(("-", "_"))) for item in rotulos)
        ):
            return False

        if (
            not all(item.replace("-", "").replace("_", "").isalnum() for item in caminho)
            or not all(item.replace("-", "").isalnum() for item in rotulos)
        ):
            return False

        return True       


    def _remover_protocolo(self, url: str) -> str:

        """Remove os protocolos HTTP e HTTPS."""

        antes, separador, depois = url.partition("://")
        if separador == "":
            return url
        elif antes.lower() in ("http", "https"):
            return depois
        else:
            return url


class ServidorRaiz:
    """Gerencia os sites e suas respectivas páginas."""

    def __init__(self, pasta_paginas="dados/paginas"):
        """Inicializa o servidor e seus componentes."""

        self._sites = {}
        self._validador = ValidadorUrl()
        self._pasta_paginas = pasta_paginas
        self._arquivos_urls = None

    def cadastrar_url(self, url):
        """Cadastra uma URL na estrutura de sites."""

        dominio, caminho = self._validador.separar_partes(url)
        if dominio not in self._sites:
            self._sites[dominio] = Site(dominio)
        self._sites[dominio].adicionar(caminho)

    def buscar_pagina(self, url):
        """Localiza uma página cadastrada."""

        dominio, caminho = self._validador.separar_partes(url)
        if dominio not in self._sites:
            raise PaginaNaoEncontradaError(f"Página não encontrada: {dominio}")
        
        pagina = self._sites[dominio].buscar(caminho)
        if pagina is None:
            endereco = "/".join([dominio] + caminho)
            raise PaginaNaoEncontradaError(f"Página não encontrada: {endereco}")

        return pagina

    def carregar_de_arquivo(self, caminho):
        """Carrega URLs a partir de um arquivo de texto."""

        self._arquivos_urls = caminho
        problemas = []
        with open(caminho, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                linha = linha.strip()
                if not linha:
                    continue
                
                try:
                    self.cadastrar_url(linha)
                except NavegadorError:
                    problemas.append(linha)
        return problemas

    def normalizar(self, url):
        """Devolve a URL sem protocolo e com o domínio em minúsculas."""
        dominio, caminho = self._validador.separar_partes(url)
        return "/".join([dominio] + caminho)

    def ler_conteudo(self, url):
        """Devolve o texto do .txt da página (ou um aviso, se não houver arquivo)."""
        dominio, caminho = self._validador.separar_partes(url)
        nome_arquivo = "+".join([dominio] + caminho) + ".txt"
        caminho_arquivo = os.path.join(self._pasta_paginas, nome_arquivo)
        try:
            with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
                return arquivo.read().strip()
        except FileNotFoundError:
            return "(Esta página ainda não tem conteúdo.)"

    def adicionar_url(self, url):
        """Cadastra a URL e a grava no urls.txt.
        Devolve a URL normalizada, ou None se ela já existia."""
        url = self.normalizar(url)

        try:
            self.buscar_pagina(url)
            return None
        except PaginaNaoEncontradaError:
            pass

        self.cadastrar_url(url)

        if self._arquivos_urls is not None:
            with open(self._arquivos_urls, "r", encoding="utf-8") as arquivo:
                texto = arquivo.read()
            with open(self._arquivos_urls, "a", encoding="utf-8") as arquivo:
                if texto and not texto.endswith("\n"):
                    arquivo.write("\n")
                arquivo.write(url + "\n")
        return url