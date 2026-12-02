"""Define as exceções personalizadas utilizadas pelo navegador."""

class NavegadorError(Exception):
    """Exceção base para os erros do navegador."""

    mensagem_padrao = "Erro do navegador."

    def __init__(self, mensagem=None):
        super().__init__(mensagem or self.mensagem_padrao)

class UrlInvalidaError(NavegadorError):
    """Indica que uma URL possui formato inválido."""

    mensagem_padrao = "A URL digitada ou cadastrada tem formato inválido."

class PaginaNaoEncontradaError(NavegadorError):
    """Indica que uma página não foi encontrada."""

    mensagem_padrao = "A URL ou o link não está cadastrado."

class HistoricoVazioError(NavegadorError):
    """Indica uma tentativa de voltar com o histórico vazio."""

    mensagem_padrao = "Tentou voltar (#back) sem nenhuma página anterior."

class LimiteDeLinksError(NavegadorError):
    """Indica que uma página ultrapassou o limite de dois links."""

    mensagem_padrao = "Tentou colocar mais de 2 links numa mesma página."

class ComandoInvalidoError(NavegadorError):
    """Indica a utilização incorreta de um comando."""
    
    mensagem_padrao = "Comando desconhecido ou sem o argumento que precisa."