"""Interpreta e executa os comandos disponíveis no navegador."""

from erros import ComandoInvalidoError

class Processador:
    """Gerencia os comandos e suas respectivas operações."""

    def __init__(self, navegador: object, servidor: object, interface: object):
        """Inicializa as referências e a tabela de comandos."""

        self._navegador = navegador
        self._servidor = servidor
        self._interface = interface

        self._tabela = {
            "#back": self._navegador.voltar,
            "#sair": self._navegador.encerrar,
            "#showhist": self._navegador.mostrar_historico,
            "#add": self._cmd_add,
            "#help": self._cmd_help,
        }

    def executar(self, texto: str):
        """Identifica e executa o comando informado."""

        comando, argumento = self._separar(texto)

        if comando not in self._tabela:
            raise ComandoInvalidoError("Comando desconhecido. Digite #help.")
        elif comando == "#add":
            if not argumento:
                raise ComandoInvalidoError("O #add precisa de uma URL.")
            return self._tabela[comando](argumento)
        elif comando and argumento:
            raise ComandoInvalidoError(f"{comando} não aceita argumento.")
        else:
            return self._tabela[comando]()
        

    def _separar(self, texto: str):
        """Separa o comando de seu argumento."""

        partes = texto.split(maxsplit=1)
        comando = partes[0]
        argumento = partes[1] if len(partes) > 1 else None
        
        return comando, argumento

    def _cmd_add(self, argumento):
        """Executa o comando de cadastro de URLs."""

        cadastrada = self._servidor.adicionar_url(argumento)
        if cadastrada:
            self._interface.mostrar_mensagem(f"URL cadastrada: {cadastrada}")
        else:
            self._interface.mostrar_mensagem("Essa URL já está cadastrada.")

    def _cmd_help(self):
        """Exibe os comandos e instruções de utilização."""
        
        ajuda = """Comandos disponíveis:
  #back        Volta para a última página visitada
  #showhist    Mostra o histórico de páginas visitadas
  #add <url>   Cadastra uma nova URL e salva no urls.txt (ex.: #add www.site.com/pagina)
  #help        Mostra esta ajuda
  #sair        Encerra o navegador

Navegação:
  Digite uma URL (ex.: www.ifpb.edu.br) para visitá-la.
  Digite /pagina para acessar um link interno da página atual.
  """

        self._interface.mostrar_mensagem(ajuda)