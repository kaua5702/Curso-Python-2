a1 = int(input('Digite o primeiro termo: '))
r = int(input('Digite a razão: '))

contador = 0
while contador <= 10:
    termo = a1 + contador * r
    print(termo)
    contador += 1

