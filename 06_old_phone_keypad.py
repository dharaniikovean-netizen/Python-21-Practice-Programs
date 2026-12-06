
message = input()

keypad = ["abc", "def", "ghi", "jkl",
          "mno", "pqrs", "tuv", "wxyz"]

letters = {}

for i in range(8):
    key = str(i + 2)

    for j in range(len(keypad[i])):
        letter = keypad[i][j]
        letters[letter] = key * (j + 1)

letters[" "] = "0"

result = []
total = 0
previous_key = ""
previous_char = ""

for char in message:
    press = letters[char]
    result.append(press)

    total = total + len(press)

    current_key = press[0]

    if char != " " and previous_char != " ":
        if current_key == previous_key:
            total = total + 2

    previous_key = current_key
    previous_char = char

print(" ".join(result))
print(total)
