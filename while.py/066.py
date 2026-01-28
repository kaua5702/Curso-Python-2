soma = 0
contador = 0
while True:
    n = int(input('Digite um número inteiro: '))
    soma += 1
    contador += 1
    if n != 999:
        continue
    else:
        break

print(f'A soma dos números é {soma}')
print(f'Você acertou em {contador} vezes')
