n = int(input('Digite um número: '))
fac = 1
contador = n

while contador > 0:
    fac *= contador
    contador -= 1

print(f'O fatorial de {n} é {fac}')

