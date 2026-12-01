# Desafio 085: Listas com pares e ímpares
# Crie um programa onde o usuário possa digitar sete valores numéricos e cadastre-os em 
# uma lista única que mantenha separados os valores pares e ímpares. No final, mostre 
# os valres pares e ímpares em ordem crescente.
lista = []
for numero in range(0,7):
    valor = int(input('Digite um valor: '))
    if valor % 2 == 0:
        lista.append(valor)