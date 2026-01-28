import random
import time
totp = 0

print('\033[0;34m-------- Bem vindo ao jogo de adivinhação --------\033[0;34m')

while True:
    pc = random.randint(1, 11)
    usuario = int(input('\033[mEscolha um número entre 1 e 10: \033[m'))
    time.sleep(1)

    if usuario > pc:
        totp += 1
        print('Menos')
        time.sleep(1)

    elif usuario < pc:
        totp += 1
        print('Mais')
        time.sleep(1)

    else:
        print(f'Parabéns você acertou em {totp} tentativas')
        time.sleep(1)