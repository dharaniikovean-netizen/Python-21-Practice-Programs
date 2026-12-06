r, s = map(int, input().split())

n = int(input())

seats = []

for i in range(r):
    row = ["." for j in range(s)]
    seats.append(row)

for i in range(n):

    command = input().split()

    if command[0] == "BOOK":

        row_name = command[1]
        start = int(command[2])
        count = int(command[3])

        row_index = ord(row_name) - ord("A")

        start_index = start - 1
        end_index = start_index + count

        if end_index > s:
            print("FAILED")

        else:
            free = True

            for j in range(start_index, end_index):
                if seats[row_index][j] == "X":
                    free = False

            if free:
                for j in range(start_index, end_index):
                    seats[row_index][j] = "X"

                print("BOOKED", row_name + str(start),
                      "to", row_name + str(start + count - 1))
            else:
                print("FAILED")

    else:

        count = int(command[1])
        booked = False

        for i in range(r):

            for j in range(s - count + 1):

                free = True

                for k in range(j, j + count):
                    if seats[i][k] == "X":
                        free = False

                if free and not booked:

                    for k in range(j, j + count):
                        seats[i][k] = "X"

                    start = j + 1
                    end = j + count

                    print("BEST", chr(65 + i) + str(start),
                          "to", chr(65 + i) + str(end))

                    booked = True
                    break

            if booked:
                break

        if not booked:
            print("HOUSEFULL")

for i in range(r):
    print(chr(65 + i), "".join(seats[i]))