with open(r"C:\Users\a8269\Documents\acmicpc\adventofcode\input.txt", "r") as f:
    nums = list(map(int, f.read().split()))


counts = {}
for n in nums:
    if n in counts: 
        counts[n] += 1
    else: 
        counts[n] = 0

answer = 1
frequents = []
for i in range(3):
    frequents = sorted(counts, key=counts.get, reverse=True)

for i in frequents[0:3]:
    answer *= i
print(answer)