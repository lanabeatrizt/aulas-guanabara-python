a = [2, 3, 4, 7]
b = a
print(a)
print(b)
b[2] = 8
print(a)
print(b)

# muda nos dois
# Cópia por referência/ligação e por valor:
# Em cópia por referência se altera uma lista copiada por referência, alterando qualquer uma delas, altera a outra… já se usar copy, List ou slice pra fazer lista nova, não tem referência e pode alterar só um.
print('**' * 10)
a = [2, 3, 4, 7]
b = a[:] # cria uma cópia do a
print(a)
print(b)
b[2] = 8
print(a)
print(b)

# ai alterar o b, não altera o a