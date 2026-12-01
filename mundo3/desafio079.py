# Desafio 079: Valores únicos em uma Lista
# Crie um programa onde o usuário possa digitar vários valores numéricos e cadastre-os em uma lista. Caso o número já exista lá dentro, 
# ele não será adicionado.
# No final, serão exibidos todos os valores únicos digitados, em ordem crescente.
lista = []
while True:
    valor = int(input('Digite um valor: '))
    if valor not in lista:
        lista.append(valor)
    else:
        print(f'Você já digitou este valor.')
    continuar = input('Deseja continuar a digitar valores? [S/N]: ')
    if continuar.lower()[0] == 'n':
        break
lista.sort()
print(f'Os valores digitados foram: {lista}')