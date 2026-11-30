arr = list(map(int, input().split()))

maxlength = max(arr); arr.remove(maxlength)

if sum(arr) > maxlength:
    print(sum(arr) + maxlength)
else:
    while sum(arr) <= maxlength:
        maxlength -= 1
    print(sum(arr) + maxlength)