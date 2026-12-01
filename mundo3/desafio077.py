# Desafio 077: Contando vogais em tupla
# Crie um programa que tenha uma tupla com várias palavras (não usar acentos). 
# Depois disso, você deve mostrar, para cada palavra, quais são as suas vogais
tupla = ('banana', 'uva', 'bala', 'sorvete', 'pizza', 'ovo', 'pudim', 'abacate', 'café')
letra = ''
for palavra in tupla:
    print(f'\nNa palavra {palavra}, temos as vogais: ', end='')
    for letra in palavra:
        if letra in 'aáãâãeéêiíoóôuú':
            print(letra, end=' ')