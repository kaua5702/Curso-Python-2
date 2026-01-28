a1 = int(input('Digite o primeiro termo: '))
r = int(input('Digite a razão: '))
contador = 0
total = 10

while True:
    while contador < total:
        termo = a1 + contador * r
        print(termo)
        contador += 1
    resposta = int(input('Deseja ver mais alguns termos? (Se sim quantos?/senão = 0)  '))
    if resposta == 0:
        break
    else:
        total += resposta
