#!/usr/bin/env python3
import argparse


def gerar_mascara(palavras):
    fonte = {
        "A": [" XXX ", "X   X", "XXXXX", "X   X", "X   X"],
        "D": ["XXXX ", "X   X", "X   X", "X   X", "XXXX "],
        "E": ["XXXXX", "X    ", "XXXX ", "X    ", "XXXXX"],
        "G": [" XXX ", "X    ", "X XXX", "X   X", " XXX "],
        "I": ["XXXXX", "  X  ", "  X  ", "  X  ", "XXXXX"],
        "L": ["X    ", "X    ", "X    ", "X    ", "XXXXX"],
        "M": ["X   X", "XX XX", "X X X", "X   X", "X   X"],
        "O": [" XXX ", "X   X", "X   X", "X   X", " XXX "],
        "P": ["XXXX ", "X   X", "XXXX ", "X    ", "X    "],
        "S": [" XXXX", "X    ", " XXX ", "    X", "XXXX "],
    }

    linhas_final = []

    for palavra in palavras:
        linhas = [""] * 5

        for letra in palavra:
            bloco = fonte.get(letra.upper(), ["     "] * 5)

            for i in range(5):
                linhas[i] += bloco[i] + "  "

        linhas_final.extend(linhas)
        linhas_final.append("")

    return linhas_final


def preencher_texto_bloco(mascara, texto):
    fluxo = " ".join(texto.split())  # limpa quebras
    cursor = 0
    tamanho = len(fluxo)

    resultado = []

    for linha in mascara:
        nova = ""
        i = 0

        while i < len(linha):
            if linha[i] == "X":
                # pega um bloco contínuo de X
                inicio = i
                while i < len(linha) and linha[i] == "X":
                    i += 1
                largura = i - inicio

                # preenche esse bloco com texto contínuo
                trecho = ""
                for _ in range(largura):
                    trecho += fluxo[cursor % tamanho]
                    cursor += 1

                nova += trecho
            else:
                nova += " "
                i += 1

        resultado.append(nova.rstrip())

    return "\n".join(resultado)


def gerar_poema(palavras, texto):
    mascara = gerar_mascara(palavras)
    return preencher_texto_bloco(mascara, texto)


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("--palavras", nargs="+", required=True)
    parser.add_argument("--texto", type=str)
    parser.add_argument("--arquivo", type=str)
    parser.add_argument("--saida", type=str)

    args = parser.parse_args()

    if args.texto:
        texto = args.texto
    elif args.arquivo:
        with open(args.arquivo, "r", encoding="utf-8") as f:
            texto = f.read()
    else:
        raise ValueError("Use --texto ou --arquivo")

    resultado = gerar_poema(args.palavras, texto)

    if args.saida:
        with open(args.saida, "w", encoding="utf-8") as f:
            f.write(resultado)
    else:
        print(resultado)


if __name__ == "__main__":
    main()
