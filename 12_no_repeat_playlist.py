n = int(input())
songs = input().split()

seen = {}
start = 0

max_length = 0
best_start = 0

for i in range(n):
    song = songs[i].lower()

    if song in seen and seen[song] >= start:
        start = seen[song] + 1

    seen[song] = i

    length = i - start + 1

    if length > max_length:
        max_length = length
        best_start = start

print(max_length)

for i in range(best_start, best_start + max_length):
    print(songs[i], end=" ")