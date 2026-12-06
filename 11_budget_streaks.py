n, budget = map(int, input().split())
arr = list(map(int, input().split()))

prefix = 0
count = 0
longest = 0

frequency = {0: 1}
first_index = {0: -1}

for i in range(n):
    prefix = prefix + arr[i]

    needed = prefix - budget

    if needed in frequency:
        count = count + frequency[needed]

    if needed in first_index:
        length = i - first_index[needed]

        if length > longest:
            longest = length

    if prefix in frequency:
        frequency[prefix] = frequency[prefix] + 1
    else:
        frequency[prefix] = 1

    if prefix not in first_index:
        first_index[prefix] = i

if count == 0:
    print("NO STREAK")
else:
    print(count, longest)