# Desafio 073: Tuplas com time de futebol
# Crie uma tupla preenchida com os 20 primeiros colocados da Tabela do Campeonato Brasileiro de Futebol, na ordem de colocação. Depois mostre:
# a) Apenas os 5 primeiros colocados
# b) Os últimos 4 colocados da tabela
# c) Uma lista com os times em ordem alfabética
# d) Em que posição na tabela está o time da Chapecoense
tupla = ('Flamengo', 'Palmeiras', 'Athletico-PR', 'Fluminense', 'Bahia', 'Cruzeiro', 'Atlético-MG', 'Santos', 'Coritiba', 'Red Bull Bragantino', 'São Paulo', 'Botafogo', 'Vitória', 'Corinthians', 'Mirassol', 'Vasco da Gama', 'Grêmio', 'Internacional', 'Remo', 'Chapecoense')
print('-=' * 15)
print(f'Lista de times: {tupla}')
print('-=' * 15)
print(f'a) Os 5 primeiros colocados: {tupla[0:5]}')
print('-=' * 15)
print(f'b) Os últimos 4 colocados: {tupla[-4:]}')
print('-=' * 15)
print(f'c) Lista em ordem alfabética: {sorted(tupla)}')
print('-=' * 15)
print(f'd) Posição Chapecoence: {tupla.index('Chapecoense') + 1}ª')