# Desafio 082: Dividindo valores em várias listas.
# Crie um programa que vai ler vários números e colocar em uma lista.
# Depois disso, crie duas listas extras que vão conter apenas os valores pares e os valores ímpares digitados, respectivamente.
# Ao final, mostre o conteúdo das três listas geradas.
lista = []
listapar = []
listaimpar = []
while True:
    valor = int(input('Digite um número: '))
    if valor not in lista:
        lista.append(valor)
        if valor % 2 == 0:
            listapar.append(valor)
        else:
            listaimpar.append(valor)
        continuar = input('Deseja continuar a digitar números? [S/N]: ').upper()[0]
        if continuar in 'N':
            break
print(f'Lista com todos os números: {lista}')
print(f'Lista de números pares: {listapar}')
print(f'Lista de números ímpares: {listaimpar}')

# Guanabara fez diferente, ele varreu a lista com for enumerate, a procura de pares e ímpares.