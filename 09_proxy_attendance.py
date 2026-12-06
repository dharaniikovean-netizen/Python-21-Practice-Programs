n = int(input())
rolls = list(map(int, input().split()))

seen = []
proxy = 0

for roll in rolls:
    if roll < 1 or roll > n:
        proxy = proxy + 1

    elif roll in seen:
        proxy = proxy + 1

    else:
        seen.append(roll)

absent = []

for i in range(1, n + 1):
    if i not in seen:
        absent.append(i)

if len(absent) == 0:
    print("Absent: none")
else:
    print("Absent:", *absent)

print("Proxy:", proxy)