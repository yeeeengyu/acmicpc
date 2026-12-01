for i in range(3):
    n = int(input())
    counts = 0
    for j in range(n):
        counts += int(input())
    if counts == 0: print(0)
    elif counts > 0: print('+')
    elif counts < 0: print('-')
    counts = 0