maior = None
menor = None
soma = 0
termo = 0

while True:
    n = int(input('Digite um número: '))
    soma += 1
    termo += 1
    if maior is None or n > maior:
        maior = n
    if menor is None or n < menor:
        menor = n
    
    resposta = input('Deseja continuar: (s/n)').lower()
    if resposta == 's':
        continue
    else:
        media = soma/ termo
        print(f'A media dos números digitados é {media:.2f}')
        print(f'O maior número é {maior}')
        print(f'O menor número é {menor}')
        break