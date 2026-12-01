# Desafio 078: Maior e Menor valores na Lista
# Faça um programa que leia 5 valores numéricos e guarde-os em uma lista.
# No final, mostre qual foi o maior e o menor valor digitado e as suas respectivas posições na lista.
lista = []
maior = 0
menor = 0
for contador in range(0,5):
    lista.append(int(input(f'Digite um valor para a posição {contador}: ')))
    if contador == 0:
        maior = menor = lista[contador]
    else:
        if lista[contador] > maior:
            maior = lista[contador]
        if lista[contador] < menor:
            menor = lista[contador]
print(f'Você digitou os valores: {lista}')
print(f'O maior valor digitado foi: {maior}, nas posições ', end='')
for indice, valor in enumerate(lista):
    if valor == maior:
        print(f'{indice}... ', end='')
print() # pra pular linha
print(f'O menor valor digitado foi: {menor}, nas posições ', end='')
for indice, valor in enumerate(lista):
    if valor == menor:
        print(f'{indice}... ', end='')
print()