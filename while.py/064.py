contador = 0

while True:
    n = int(input('Digite um número inteiro: '))
    if n != 999:
        print('Errado')
        contador += 1
        continue
    else:
        print('Acertou!')
        print(f'Você tentou {contador} vezes até acertar')
        break