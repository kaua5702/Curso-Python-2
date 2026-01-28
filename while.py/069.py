maior = 0
homem = 0
mulher20 = 0

while True:
    idade = int(input('Digite sua idade: '))
    sexo = input('Digite seu sexo (M/F): ').upper()
    resposta = input('Deseja continuar? (s/n): ').lower()
    maior = idade >= 18
    homem = 'M' in sexo
    mulher20 = 'F' in sexo and idade > 20
    if resposta == 's':
        continue
    else:
        break

print(f'{maior} pessoas tem mais de 18 anos')
print(f'{homem} homens foram cadastrados')
print(f'{mulher20} mulheres tem mais de 20 anos ')

