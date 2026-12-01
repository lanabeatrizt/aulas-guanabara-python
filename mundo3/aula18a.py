teste = list()
teste.append('Gustavo')
teste.append(40)
galera = list()
galera.append(teste[:]) # fazendo uma cópia, senão cria liagação e muda td
teste[0] = 'Maria'
teste[1] = 22
galera.append(teste[:])
print(galera)