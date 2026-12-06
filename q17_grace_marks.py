n = int(input())

topper = "none"
highest = -1

for i in range(n):
    data = input().split()

    name = data[0]

    marks = []
    for j in range(1, 6):
        marks.append(int(data[j]))

    failed = 0
    fail_index = -1

    for j in range(5):
        if marks[j] < 35:
            failed = failed + 1
            fail_index = j

    grace = False

    if failed == 1 and marks[fail_index] >= 30:
        marks[fail_index] = 35
        grace = True

    total = sum(marks)

    if failed == 0 or grace:
        if grace:
            print(name + ": Total", total, "PASS (Grace)")
        else:
            print(name + ": Total", total, "PASS")

        if total > highest:
            highest = total
            topper = name

    else:
        print(name + ": Total", total, "FAIL")

print("Topper:", topper)