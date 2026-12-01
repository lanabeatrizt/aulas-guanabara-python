# Desafio 084: Lista composta e análise de dados
# Faça um programa que leia nome e peso de várias pessoas, guardando tudo em uma lista.
# No final mostre:
# a) Quantas pessos foram cadastradas.
# b) Uma listagem com as pessoas mais pesadas.
# c) Uma listagem com as pessoas mais leves.

lista = []
contador = 0
while True:
    nome = input('Digite o nome: ')
    peso = float(input('Digite o peso: '))
    lista.append(nome)
    lista.append(peso)
    contador += 1
    continuar = input('Deseja continuar? [S/N]')
    if continuar.lower()[0] == 'n':
        break
print(f'a) Foram cadastradas {contador} pessoas')