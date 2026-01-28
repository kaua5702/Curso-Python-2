total = 0
mil = 0
menor = 0
nome_menor = ''
primeiro_produto = True

while True:
    nome = input('Digite o nome do produto: ')
    preço = float(input('Digite o preço: '))
    total += preço
    
    if preço >= 1000:
        mil += 1
    
    if primeiro_produto or preço < menor:
        menor = preço
        nome_menor = nome
        primeiro_produto = False
    
    resposta = input('Deseja continuar? (s/n) ').lower()    
    if resposta != 's':
        break

    else:
        print(f'\nO total ficou R$ {total:.2f}')
        print(f'{mil} produto(s) custam mais de mil reais')
        print(f'{nome_menor} é o produto mais barato, custando R$ {menor:.2f}')

