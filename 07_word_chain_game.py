
p = int(input())
n = int(input())

words = input().split()

used = []
previous = ""
longest = words[0]
loser_found = False

for i in range(n):
    word = words[i]
    small_word = word.lower()

    player = (i % p) + 1
    reason = ""

    if len(word) < 3:
        reason = "TOO SHORT"

    elif i > 0 and small_word[0] != previous[-1]:
        reason = "WRONG START"

    elif small_word in used:
        reason = "REPEATED"

    if reason != "":
        print("Player", player, "loses at turn",
              i + 1, ":", reason)
        loser_found = True
        break

    used.append(small_word)
    previous = small_word

    if len(word) > len(longest):
        longest = word

if loser_found == False:
    print("No one lost. Longest word:", longest)
