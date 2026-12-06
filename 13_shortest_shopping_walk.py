s = input()

required = len(set(s))

seen = {}
start = 0

min_length = len(s)
best_start = 0

for end in range(len(s)):
    ch = s[end]

    if ch in seen:
        seen[ch] = seen[ch] + 1
    else:
        seen[ch] = 1

    while len(seen) == required:

        length = end - start + 1

        if length < min_length:
            min_length = length
            best_start = start

        first = s[start]
        seen[first] = seen[first] - 1

        if seen[first] == 0:
            del seen[first]

        start = start + 1

print(min_length, best_start + 1)
print(s[best_start:best_start + min_length])