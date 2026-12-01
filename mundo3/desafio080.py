# Desafio 080: Lista ordenada sem repetições.
# Crie um programa onde o usuário possa digitar cinco valores numéricos e cadastre-os em uma lista, 
# já na posição correta de inserção (sem usar o sort()).
# No final, mostre a lista ordenada na tela.
lista = []
for contador in range(0,5):
    valor = int(input('Digite um valor: '))
    if contador == 0 or valor > lista[len(lista)-1]: # ou usar lista[-1]:
        lista.append(valor)
        print(f'Adicionado ao final da lista')
    else:
        posicao = 0
        while posicao < len(lista):
            if valor <= lista[posicao]:
                lista.insert(posicao, valor)
                print(f'Adicionado na posição {posicao}')
                break
            posicao += 1
print(f'Os valores digitados, ordenadamente, foram: {lista}')