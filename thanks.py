import random

player_score = 0
ai_score = 0
draws = 0

moves = {
    "rock": 0,
    "paper": 0,
    "scissors": 0
}

def ai_move():
    if moves["rock"] == 0 and moves["paper"] == 0 and moves["scissors"] == 0:
        return random.choice(["rock", "paper", "scissors"])

    most_used = max(moves, key=moves.get)

    if most_used == "rock":
        return "paper"
    elif most_used == "paper":
        return "scissors"
    else:
        return "rock"

print("=" * 40)
print(" ROCK PAPER SCISSORS WITH AI ")
print("=" * 40)
print("Type rock, paper or scissors")
print("Type exit to quit")

while True:

    player = input("\nYour move: ").lower()

    if player == "exit":
        break

    if player not in ["rock", "paper", "scissors"]:
        print("Invalid move! Try again.")
        continue

    moves[player] += 1

    computer = ai_move()

    print("AI chose:", computer)

    if player == computer:
        print("It's a Draw!")
        draws += 1

    elif (
        (player == "rock" and computer == "scissors") or
        (player == "paper" and computer == "rock") or
        (player == "scissors" and computer == "paper")
    ):
        print("You Win!")
        player_score += 1

    else:
        print("AI Wins!")
        ai_score += 1

    print("\nScoreboard")
    print("You :", player_score)
    print("AI  :", ai_score)
    print("Draw:", draws)

print("\n========== FINAL RESULT ==========")
print("Your Score :", player_score)
print("AI Score   :", ai_score)
print("Draws      :", draws)

print("\nMove Statistics")
print("Rock     :", moves["rock"])
print("Paper    :", moves["paper"])
print("Scissors :", moves["scissors"])

if player_score > ai_score:
    print("\nCongratulations! You beat the AI.")
elif ai_score > player_score:
    print("\nThe AI wins the game!")
else:
    print("\nThe game ended in a draw.")

print("\nThanks for playing!")