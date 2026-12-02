"""Módulo principal responsável por inicializar e executar o navegador."""


from pathlib import Path
from time import sleep

from interface_console import InterfaceConsole
from servidor import ServidorRaiz
from navegador import Navegador


def main():

    """Prepara os componentes e inicia a navegação."""

    print("Preparando o navegador...")

    PASTA_BASE = Path(__file__).resolve().parent
    PASTA_DADOS = PASTA_BASE / "dados"
    ARQUIVO_URLS = PASTA_DADOS / "urls.txt"

    interface = InterfaceConsole()
    servidor = ServidorRaiz(str(PASTA_DADOS / "paginas"))
    problemas = servidor.carregar_de_arquivo(str(ARQUIVO_URLS))

    sleep(1)
    interface.limpar_tela()

    if problemas:
        interface.mostrar_mensagem("Linhas com problema: " + ", ".join(problemas))

    Navegador(interface, servidor).iniciar()


if __name__ == "__main__":
    main()
