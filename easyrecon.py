import argparse
import os
import socket
import sys

from dns_resolver import dns_direto, dns_reverso

OPCOES_VALIDAS = {"0", "1"}


def limpar_terminal():
    if sys.stdout.isatty() and os.environ.get("TERM"):
        os.system("clear")


def resolver_alvo(host):
    try:
        socket.inet_aton(host)
    except OSError:
        return dns_direto(host)

    return dns_reverso(host)


def executar_dns():
    print("\n=== EasyRecon | Resolução DNS ===")

    host = input(
        "\nDigite o IPv4 do host ou seu nome de domínio: "
    )

    resultado = resolver_alvo(host)

    print(f"\n{resultado}")


def main():
    while True:
        print("\n=== EasyRecon ===")
        print("\n1. Resolução DNS")
        print("0. Sair")

        escolha = input(
            "\nDigite o número da opção desejada: "
        )

        if escolha not in OPCOES_VALIDAS:
            print("\nEscolha uma opção válida.\n")
            continue

        if escolha == "0":
            print("\nEncerrando o programa...\n")
            break

        if escolha == "1":
            limpar_terminal()
            executar_dns()


def executar_cli():
    parser = argparse.ArgumentParser(description="Menu de resolução DNS do EasyRecon")
    modo = parser.add_mutually_exclusive_group()
    modo.add_argument("--demo", action="store_true", help="mostra uma demonstração local")
    modo.add_argument("--menu", action="store_true", help="abre o menu interativo")
    args = parser.parse_args()

    if args.demo:
        for alvo in ("localhost", "127.0.0.1"):
            print(f"\n=== EasyRecon | {alvo} ===")
            print(resolver_alvo(alvo))
        return

    limpar_terminal()
    try:
        main()
    except EOFError:
        print("\nEntrada encerrada.")


if __name__ == "__main__":
    executar_cli()
