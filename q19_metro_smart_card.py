balance = int(input())
n = int(input())

done = 0
blocked = 0
spent = 0

for i in range(1, n + 1):

    start, end, hour = map(int, input().split())

    stations = abs(end - start)

    fare = 10 + stations * 2

    if 8 <= hour <= 10 or 17 <= hour <= 19:
        fare = fare + 5

    if balance >= fare:

        balance = balance - fare

        spent = spent + fare
        done = done + 1

        print("Trip", i, ":", fare, "| Balance", balance)

    else:

        blocked = blocked + 1

        print("Trip", i, ": BLOCKED (need", fare, ", have", balance, ")")

print("Done", done, ", Blocked", blocked, ", Spent", spent)