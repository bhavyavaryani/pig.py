import random

def roll():
    min_value = 1
    max_value = 6
    roll = random.randint(min_value,max_value)

    return roll
while True:
    players = input("Enter the numbers of player in the game(2-4): ")
    if players.isdigit():
        players = int(players)
        if 2 <= players <= 4:
            break
        else:
            print("Must be 2 - 4 players.")
    else:
        print("invalid option!,try again")

winning_score = 50
player_scores = [0 for _ in range(players)]

print(player_scores)

while max(player_scores) < winning_score:
    for player_index in range(players):
        print(f"\nplayer number {(player_index) + 1} turn has just started\n")
        print(f"Your total scores is {player_scores[player_index]} \n")
        current_score = 0

        while True:
            should_role = input("Would you like to roll (y)? ")
            if should_role != "y":
                break

            value = roll()
            if value == 1:
                print("You loose the points!,turn done")
                break
            else:
                current_score += value
                print(f"You rolled a {value}")

            print(f"Your score is {current_score}")

        player_scores[player_index] += current_score
        print(f"Your total score is {player_scores[player_index]}")

max_score = max(player_scores)
winning_score_idx = player_scores.index(max_score)
print(f"player number {(winning_score_idx) + 1} is the winner with the score of {max_score}")












