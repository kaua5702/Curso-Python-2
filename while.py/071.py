print('=-=' * 20)
print('\n  Bem vindo(a) ao nosso banco!!!')
print('=-=' * 20)

while True:
    n1 = print('R$ 1')
    n2 = print('R$ 10')
    n3 = print('R$ 20')
    n4 = print('R$ 50')
    valor = int(input('Digite um valor para saque: '))
    
    notas_50 = valor // 50
    resto = valor % 50   

    notas_20 = resto // 20
    resto = resto % 20

    notas_10 = resto // 10
    resto = resto % 10

    notas_1 = resto

    continuar = input('\nDeseja fazer outro saque? (s/n): ').lower()
    if continuar != 's':
        print(f'Será entregue {notas_50} notas de R$50\n{notas_20} notas de R$20\n{notas_10} notas de R$10\n E {notas_1} notas de R$1')
        print('\nObrigado por usar nosso banco! 🏦')
        break
