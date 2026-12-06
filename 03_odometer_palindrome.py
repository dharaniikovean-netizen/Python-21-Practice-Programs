t = int(input())

for i in range(t):

    num = int(input())

    for distance in range(1, 1000001):

        value = (num + distance) % 1000000

        s = str(value).zfill(6)

        left = 0
        right = 5

        while left < right:

            if s[left] != s[right]:
                break

            left = left + 1
            right = right - 1

        if left >= right:
            print(s, distance)
            break