lanche = ('Hambúrguer', 'Suco', 'Pizza', 'Pudim', 'Batata Frita')       # Variável "lanche" é inicializada com valores dentro de (), virando uma tupla

for pos, comida in enumerate(lanche):       # "pos" e "comida" são as variáveis de repetição, e "enumerate" mostra o dado e a posição dos valores de "lanche"
    print(f'Eu vou comer {comida} na posição {pos}')
