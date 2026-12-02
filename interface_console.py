"""Gerencia a entrada e saída de informações pelo terminal."""

import os

class InterfaceConsole:
    """Gerencia a entrada e saída de informações pelo terminal."""

    def ler_entrada(self) -> str:
        """Recebe uma URL ou comando digitado pelo usuário."""

        return input("URL: ").strip()


    def limpar_tela(self) -> None:
        """Limpa o terminal."""
        
        os.system("cls" if os.name == "nt" else "clear")


    def mostrar_pagina(self, url: str, links: list, conteudo: str = "") -> None:
        """Exibe o conteúdo e os links de uma página."""
        
        print(f"url: {url}")
        if conteudo:
            print("---------------")
            print(conteudo)
            print("---------------")
        print("Página encontrada!")
        print()
        if links:
            print("Links disponíveis:")
            for link in links:
                print(f"  {link}")
        else:
            print("Esta página não tem links internos.")
        print("---------------")


    def mostrar_mensagem(self, texto: str):
        """Exibe mensagens no terminal."""
        print(texto)


    def mostrar_historico(self, urls: list, home: str) -> None:
        """Exibe o histórico de visitas e a página atual."""

        historico = "".join(f"[{url}]" for url in urls)

        print(f"Histórico de Visitas: {historico or '[ ]'}")
        print(f"Home: [{home or ' '}]")


    def mostrar_percurso(self, urls: list) -> None:
        """Exibe a sequência de páginas visitadas."""
        if not urls:
            print("Nenhuma página visitada ainda.")
            return
        print("Páginas visitadas: " + "".join(f"[{url}]" for url in urls))