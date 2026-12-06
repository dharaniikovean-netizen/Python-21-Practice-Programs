
n = int(input())
arr = list(map(int, input().split()))

count = 1
max_count = 1

start = 1
best_start = 1

for i in range(1, n):

    if arr[i] > arr[i - 1]:
        count = count + 1

    else:
        count = 1
        start = i + 1

    if count > max_count:
        max_count = count
        best_start = start

print(max_count, best_start)
