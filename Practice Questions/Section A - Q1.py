cap = int(input())
N = int(input())
a = list(map(int, input().split()))

total = 0
count = 0

for i in a:
    if total + i > cap:
        break
    else:
        total += i
        count += 1

if count == N:
    print("ALL IN", total)
else:
    print(count, total, "WAITING", N-count)