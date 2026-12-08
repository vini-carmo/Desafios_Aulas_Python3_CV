valores = list()      # Aqui a função "list()" faz com que a variável "valores" seja uma lista

for cont in range(0, 3):    # Aqui utilizo o laço "for" e a função "append" para receber os valores da lista pelo usuário
    valores.append(int(input('Digite um valor: ')))
print(valores)

for c, v in enumerate(valores):     # Aqui "enumerate" mostra as posições (c) e os valores (v) da lista "valores"
    print(f'Na posição {c} encontrei o valor {v}')
print(f'\nCheguei ao final da lista.')
