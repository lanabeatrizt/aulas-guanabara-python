galera = []
dado = []
maiores = menores = 0
for contador in range(0,3):
    dado.append(input('Nome: '))
    dado.append(int(input('Idade: ')))
    galera.append(dado[:]) # assim cria cópia de dados, senão qdo der o clear, apaga a ligação toda
    dado.clear() # limpa pra pode reutilizar e adicionar até acabar o range
print(galera)

for pessoa in galera:
    if pessoa[1] >= 18:
        print(f'{pessoa[0]} é maior de idade.')
        maiores +=1
    else:
        print(f'{pessoa[0]} é menor de idade.')
        menores += 1

print(f'Temos {maiores} maiores e {menores} menores de idade.')