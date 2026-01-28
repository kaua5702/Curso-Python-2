n = int(input('Digite um número inteiro: '))
print(f'A sequencia de fibonacci com {n} termos é: ')   
a = 0
b = 1
contador = 0

while contador < n:
    print(a)
    proximo = a + b
    a = b = proximo
    contador += 1
