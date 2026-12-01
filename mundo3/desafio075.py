# Desafio 075: Análise de dados em uma Tupla
# Desenvolva um programa que leia quatro valores pelo teclado e guarde-os em uma tupla. No final, mostre:
# a) Quantas vezes apareceu o valor 9
# b) Em que posição foi digitado o primeiro valor 3
# c) Quais foram os números pares
tupla = (int(input('Digite um valor: ')), int(input('Digite um valor: ')), int(input('Digite um valor: ')), int(input('Digite um valor: ')))
print(f'Você digiou os valores: {tupla}')
print(f'a) Número de vezes que o 9 apareceu: {tupla.count(9)} vez(es)')
if 3 in tupla:
    print(f'b) O número 3 aparece na posição {tupla.index(3)}')
else:
    print(f'b) O número 3 não está na tupla.')
print(f'c) Os números pares são: ', end = '')
for numero in tupla:
    if numero % 2 == 0:
        print(numero, end = ' ')