# Aula 16: Manipulação
# Tuplas são imutáveis

lanche = ('Hambúrguer', 'Suco', 'Pizza', 'Pudim')
print(lanche)
print(lanche[1])
print(lanche[-1])
print(lanche[1:3])
print(lanche[2:])
print(lanche[:2])
print(lanche[-2:])
print(len(lanche))

# testes com for
for comida in lanche:
    print(f'Eu vou comer {comida}')
# ou pra pegar a posição
for contador in range(0, len(lanche)):
    print(f'Eu vou comer {lanche[contador]} na posição {contador}')
# ou pra tb pegar posição
for posicao, comida in enumerate(lanche):
    print(f'Eu vou comer {comida} na posição {posicao}')

# organizando - o sorted só ordena, não altera a tupla - vc nota que ele coloca como lista
print(sorted(lanche))