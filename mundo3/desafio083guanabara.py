# Desafio 083: Validando expressões matemáticas
# Crie um programa onde o usuário digite uma expressão qualquer que use parênteses. 
# Seu aplicativo deverá analisar se a expressão passada está com os parênteses abertos e fechados na ordem correta.

expressao = input('Digite uma expressão que use parênteses: ')
lista = []
for simbolo in lista:
    if simbolo == '(':
        lista.append('(')
    elif simbolo == ')':
        if len(lista) > 0:
            lista.pop() # remove o último elemento da lista
        else:
            lista.append(')')
            break
if len(lista) == 0: # pq não sobrou nada, era tudo parzinho abre e fecha
    print('Sua expressã está válida.')
else:
    print('Sua expressão está inválida.')