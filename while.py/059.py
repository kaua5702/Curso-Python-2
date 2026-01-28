while True:
    n1 = float(input('Digite um número: '))
    n2 = float(input('Digite um número: '))
    
    print('[1] somar')
    print('[2] multiplicar')
    print('[3] maior')
    print('[4] novos números')
    print('[5] sair')
    resposta = input('Selecione uma das opções acima: ')

    if resposta == '1':
        soma = n1 + n2
        print(f'A soma de {n1} + {n2} é {soma}')
        continue

    elif resposta == '2':
        mult = n1 * n2
        print(f'{n1} X {n2} é {mult}')
        continue

    elif resposta == '3':
        if n1 > n2:
            maior = n1
        elif n1 < n2:
            maior = n2
        print(f'O maior número é {maior}')
        continue

    elif resposta == '4':
        continue

    elif resposta == '5':
        print('Encerrando...')
        break

    else:
        print('Selecione uma opção válida')
        continue

    
