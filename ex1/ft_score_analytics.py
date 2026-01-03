import sys

args = sys.argv
count = len(args)

print("=== Player Score Analytics ===")


if count < 2:
    print("No scores provided. Usage: python3", end=" ")
    print("ft_score_analytics.py <score1> <score2> ...")

else:
    scores = []

    for i in range(1, count):
        try:
            scores.append(int(args[i]))
        except ValueError:
            print(f"Invalid score: {args[i]}. All scores must be numbers.")
            sys.exit(1)

    players = len(scores)
    total = sum(scores)
    high = max(scores)
    low = min(scores)

    print(f"Scores processed: {scores}")
    print(f"Total players: {players}")
    print(f"Total score: {total}")
    print(f"Average score: {total / players:.1f}")
    print(f"High score: {high}")
    print(f"Low score: {low}")
    print(f"Score range: {high - low}")
