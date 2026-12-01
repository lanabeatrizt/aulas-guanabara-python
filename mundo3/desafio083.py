# Desafio 083: Validando expressões matemáticas
# Crie um programa onde o usuário digite uma expressão qualquer que use parênteses. 
# Seu aplicativo deverá analisar se a expressão passada está com os parênteses abertos e fechados na ordem correta.

expressao = input('Digite uma expressão que use parênteses: ')
if expressao.count(')') == expressao.count('('):
    print('Expressão válida')
else:
    print('Expressão inválida')