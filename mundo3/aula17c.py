lista = []
for contador in range(0,5):
    lista.append(int(input('Digite um valor: ')))
print(lista)

for indice, item in enumerate(lista):
    print(f'Na posição {indice}, temos o valor {item}')