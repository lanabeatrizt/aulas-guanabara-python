# Aula 16:
a = (2, 5, 4)
b = (5, 8, 1, 2)
c = b + a
print(a)
print(b)
# a c junta as duas
print(c)
print(f'C tem {len(c)} itens')
print(f'Quantos 5 tem no c: {c.count(5)}')
print(f'Em que posição está o número 2: {c.index(2)}') # pega a posição da primeira ocorrência
print(c.index(5, 1)) # deslocamento, começa a ver da posição 1 em diante