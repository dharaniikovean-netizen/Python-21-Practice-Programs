codes = input().upper().split()

menu = {
    "T": ["Tea", 10],
    "C": ["Coffee", 15],
    "S": ["Samosa", 12],
    "V": ["Vada", 8],
    "P": ["Puff", 20]
}

count = {
    "T": 0,
    "C": 0,
    "S": 0,
    "V": 0,
    "P": 0
}

invalid = 0
total = 0

for code in codes:
    if code in menu:
        count[code] = count[code] + 1
    else:
        invalid = invalid + 1

for code in menu:
    if count[code] > 0:
        name = menu[code][0]
        price = menu[code][1]

        amount = count[code] * price
        total = total + amount

        print(name, "x", count[code], "=", amount)

print("Invalid codes:", invalid)
print("Total:", total)