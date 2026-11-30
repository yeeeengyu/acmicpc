n = int(input())

count = []
temp = 0
for i in range(n):
    m = int(input())

    while m >= 25:
        m -= 25
        temp += 1

    count.append(temp)
    temp = 0
    while m >= 10:
            m -= 10
            temp += 1

    count.append(temp)
    temp = 0
    while m >= 5:
            m -= 5
            temp += 1
    
    count.append(temp)
    temp = 0
    while m >= 1:
            m -= 1
            temp += 1
    
    count.append(temp)
    print(*count)
    count = []
    temp=0