# Desafio 081: Extraindo dados de uma Lista.
# Crie um programa que vai ler vários números e colocar em uma lista.
# Depois disso, mostre:
# a) Quantos números foram digitados.
# b) A lista de valores, ordenada de forma descrescente.
# c) Se o valor 5 foi digitado e está ou não na lista.
lista = []
while True:
    valor = int(input('Digite um valor: '))
    lista.append(valor)
    continuar = input('Deseja continuar digitando valores? S/N: ').upper()[0]
    if continuar == 'N':
        break
print(f'a) Foram digitados {len(lista)} valores.')
print(f'b) A lista ordenada de forma descrescente é: {sorted(lista, reverse=True)}.')
if 5 in lista:
    print(f'c) O valor 5 está na lista.')
else:
    print(f'c) O valor 5 não está na lista.')