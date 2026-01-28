import random

print('=-=' * 20)
print('    Bem vindo ao jogo de ímpar e par!!')
print('=-=' * 20)
sequencia = 0

while True:
    escolha = int(input('Escolha 1 para ímpar ou 2 para par: '))
    pc = random.randint(1, 50)
    us = int(input('Escolha um número: '))
    print(f'O computador escolheu {pc} e você escolheu {us} ')
    if escolha == 1: 
        if (us + pc) % 2 != 0:
            sequencia += 1
            print('Você ganhou!!')
            continue
        else:
            print('Você perdeu!!')
            print(f'Sua sequencia final foi de {sequencia} acertos')
            break

    elif escolha == 2:
        if (us + pc) % 2 == 0:
            sequencia += 1
            print('Você ganhou!!')
            continue
        else:
            print('Você perdeu!!')
            print(f'Sua sequencia final foi de {sequencia} acertos')
            break

    else:
        print('Selecione um número válido')
        continue