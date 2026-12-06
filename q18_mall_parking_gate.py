n = int(input())

cars = {}
total = 0

for i in range(n):
    action, car, time = input().split()

    hour, minute = map(int, time.split(":"))
    current_time = hour * 60 + minute

    if action == "IN":

        if car in cars:
            print(car, "ALREADY INSIDE")
        else:
            cars[car] = current_time

    else:

        if car not in cars:
            print(car, "NOT FOUND")

        else:
            entry_time = cars[car]

            stay = current_time - entry_time

            hours = (stay + 59) // 60

            if hours < 1:
                hours = 1

            fee = 20 + (hours - 1) * 10

            print(car, "paid", fee, "for", stay, "min")

            total = total + fee

            del cars[car]

print("Still inside:", len(cars))
print("Collected:", total)