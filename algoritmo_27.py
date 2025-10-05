ibov = ['PETR4','BBAS3','USIMS','GGBR4','VALE3']

# o elemento de índice 2 ao índice 3
print(ibov[2:4])
# o elemento do índice 1 até o último
print(ibov[1:])
# Do elemento inicial (zero) ao elemento 2
print(ibov[:3])

# Do elemento inciial ao último saltando de 2 em 2
print(ibov[0:5:2])
# Selecionar os três últimos elementos da lista
print(ibov[-3:])
# Selecionar os 2 primeiros elementos da lista
print(ibov[:-3])