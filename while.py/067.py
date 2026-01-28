
while True:
    n = int(input('\n   Digite um número para ver sua tabuada: '))
    print('=-='*20)
    if n < 0:
        break
    for i in range(1, 11):
        print(f' {n} X {i} = {n * i}')
        continue