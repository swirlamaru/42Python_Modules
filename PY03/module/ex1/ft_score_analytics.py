import sys

if __name__ == "__main__":
    print("=== Player Score Analytics ===")

    if (len(sys.argv) > 1):
        scores = []
        i = 0
        total = 0
        highest = 0
        lowest = 0
        error = False
        while (i < len(sys.argv)):
            if (i != 0):
                try:
                    scores.append(int(sys.argv[i]))
                except ValueError:
                    print("Invalid argument: ", end="")
                    print(f"\"{sys.argv[i]}\" when converting to int")
            i += 1
        if (len(scores) == 0):
            print("No scores provided. Usage: python3 ", end="")
            print("ft_score_analytics.py <score1> <score2> ...")
            error = True
        if (error is False):
            i = 0
            lowest = max(scores)
            print("Scores processed: [", end="")
            while (i < len(scores)):
                if (scores[i] > highest):
                    highest = scores[i]
                if (scores[i] < lowest):
                    lowest = scores[i]
                total += scores[i]
                if (len(scores) == 0 or i == 0):
                    print(scores[i], end="")
                elif (i != 0):
                    print(f", {scores[i]}", end="")
                i += 1
            print("]")
            print(f"Total players: {i}")
            print(f"Total score: {total}")
            print(f"Average score: {total / len(scores)}")
            print(f"High score: {highest}")
            print(f"Low score: {lowest}")
            print(f"Score range: {max(scores) - min(scores)}")
    else:
        print("No arguments provided")
