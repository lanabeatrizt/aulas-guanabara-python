# Desafio 078: Maior e Menor valores na Lista
# Faça um programa que leia 5 valores numéricos e guarde-os em uma lista.
# No final, mostre qual foi o maior e o menor valor digitado e as suas respectivas posições na lista.
lista = [int(input('Digite um valor: ' )), int(input('Digite um valor: ' )), int(input('Digite um valor: ' )), int(input('Digite um valor: ' )), int(input('Digite um valor: ' ))]
maior = max(lista)
menor = min(lista)
print(f'O maior valor digitado foi: {maior}, na posição: {lista.index(maior)}')
print(f'O menor valor digitado foi: {menor}, na posição: {lista.index(menor)}')

# esse só pega o indice do primeiro valor, se for repetido, não pega
# vide versão da aula, mais correta