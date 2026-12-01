# Desafio 076: Lista de preços com tupla
# Crie um programa que tenha uma tupla única com nomes de produtos e seus respectivos preços, na sequência.
# No final, mostre uma listagem de preços, organizando os dados em forma tabular.
# obs: saída bonitinha alinha com pontinhos tipo uma planilha no texto
listagem = ('Pão', 2, 'Leite', 4.50, 'Café', 10, 'Queijo', 8.99, 'Biscoito', 7.99)
print('-'* 40)
print(f'{"Lista de Preços do Mercadinho":^40}')
print('-'* 40)
for posicao in range(0, len(listagem)):
    if posicao % 2 == 0:
        print(f'{listagem[posicao]:.<30}', end='')
    else:
        print(f'R$ {listagem[posicao]:>7.2f}')
print('-'* 40)