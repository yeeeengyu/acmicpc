n, b = input().split()
n = list(n); b = int(b)
digits = len(n) - 1
ans = []
for i in n:
    if i.isdigit():
        ans.append(int(i) * b**digits)
    else: 
        ans.append((ord(i)-55) * b**digits)

    digits -= 1
print(sum(ans))