import sys

print("=== Player Score Analytics ===")

if len(sys.argv) == 1:
    print(f"No scores provided. Usage: python3 {sys.argv[0]} <score1> <score2>...")
    exit()

scores = []
i = 1
while i < len(sys.argv):
    try:
        score = int(sys.argv[i])
        scores.append(score)
    except:
        print(f"Invalid score ignored: {sys.argv[i]}")
    i += 1
total_players = len(scores)
total_score = sum(scores)
average = total_score / total_players
high = max(scores)
low = min(scores)
score_range = high - low

print("Scores processed:", scores)
print("Total players:", total_players)
print("Average score:", average)
print("High score:", high)
print("Low score:" ,low)
print("Score range:", score_range)

