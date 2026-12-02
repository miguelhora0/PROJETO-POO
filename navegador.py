"""Controla o funcionamento e a navegação entre páginas."""


from erros import NavegadorError, PaginaNaoEncontradaError
from pilha import Pilha
from processar_comandos import Processador


class Navegador:
    """Gerencia as visitas, o histórico e os comandos do navegador."""

    def __init__(self, interface, servidor):
        """Inicializa os componentes e o estado do navegador."""

        self._interface = interface
        self._servidor = servidor
        self._historico = Pilha()
        self._processador = Processador(self, servidor, interface)
        self._home = None
        self._ativo = False


    def iniciar(self):
        """Executa o ciclo principal de navegação."""
        
        self._ativo = True

        while self._ativo:
            self._interface.mostrar_historico(self._historico.listar(), self._home)

            self._interface.mostrar_mensagem(
                "Digite a URL ou #back para voltar e #help para ver os comandos"
            )
            entrada = self._interface.ler_entrada()
            try:
                self.processar(entrada)
            except NavegadorError as erro:
                self._interface.mostrar_mensagem(str(erro))


    def processar(self, entrada):
        """Identifica e encaminha URLs ou comandos."""

        entrada = entrada.strip()

        if not entrada:
            return

        if entrada.startswith("#"):
            self._processador.executar(entrada)

        elif entrada.startswith("/"):
            url = self._montar_url_interna(entrada)
            self.visitar(url)

        else:
            self.visitar(entrada)


    def _montar_url_interna(self, caminho):
        """Constrói uma URL completa a partir de um link interno."""
        if self._home is None:
            raise PaginaNaoEncontradaError(
                "Não é possível acessar um link interno sem uma página atual."
            )

        return self._home.rstrip("/") + "/" + caminho.lstrip("/")


    def mostrar_historico(self):
        """Apresenta o percurso de navegação."""

        percurso = self._historico.listar()
        if self._home is not None:
            percurso.append(self._home)
        self._interface.mostrar_percurso(percurso)


    def visitar(self, url):
        """Acessa uma página e atualiza o histórico."""

        pagina = self._servidor.buscar_pagina(url)
        url = self._servidor.normalizar(url)
        conteudo = self._servidor.ler_conteudo(url)

        self._interface.limpar_tela()

        if url != self._home:
            if self._home is not None:
                self._historico.empilhar(self._home)
            self._home = url
        else:
            self._interface.mostrar_mensagem("Página recarregada!")

        self._interface.mostrar_pagina(url, pagina.listar_links(), conteudo)


    def voltar(self):
        """Retorna à página anterior do histórico."""

        self._home = self._historico.desempilhar()
        self._interface.limpar_tela()

        url = self._home
        pagina = self._servidor.buscar_pagina(url)
        conteudo = self._servidor.ler_conteudo(url)

        self._interface.mostrar_pagina(url, pagina.listar_links(), conteudo)
        

    def encerrar(self):
        """Finaliza a execução do navegador."""

        self._ativo = False
