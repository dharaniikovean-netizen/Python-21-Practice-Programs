
balls = input().split()

total_runs = 0
wickets = 0
over_runs = 0
legal_balls = 0
over = 1
has_delivery = False

for ball in balls:
    has_delivery = True

    if ball == "W":
        wickets = wickets + 1
        legal_balls = legal_balls + 1

    elif ball == "Wd" or ball == "Nb":
        total_runs = total_runs + 1
        over_runs = over_runs + 1

    else:
        runs = int(ball)
        total_runs = total_runs + runs
        over_runs = over_runs + runs
        legal_balls = legal_balls + 1

    if legal_balls == 6:
        print("Over", over, ":", over_runs,
              "runs, Score", str(total_runs) + "/" + str(wickets))

        over = over + 1
        over_runs = 0
        legal_balls = 0
        has_delivery = False

if has_delivery:
    print("Over", over, "(", legal_balls,
          "balls):", over_runs,
          "runs, Score", str(total_runs) + "/" + str(wickets))
