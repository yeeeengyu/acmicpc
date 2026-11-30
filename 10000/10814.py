n = int(input())
members=[]
for i in range(n):
    a, b = input().split()
    members.append((int(a), i, b))

for a, i, b in sorted(members): print(a, b)