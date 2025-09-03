def main():
    difficulty = str(input("Difficulty or Casual? "))
    if not (difficulty == "Difficulty" or difficulty == "Casual"):
        print("Enter a valid difficulty")
        return

    players = input("Multiplayer or Single-player?")
    if not (players == "Multiplayer" or players == "Single-player"):
        print("Enter a valid player")
        return

    if difficulty == "Difficulty" and players == "Multiplayer":
        recommend("Poker")
    elif difficulty == "Difficulty" and players == "Single-player":
        recommend("Klondike")
    elif difficulty == "Casual" and players == "Multiplayer":
        recommend("Hearts")
    else:
        recommend("Clock")

def recommend(game):
    print("You might like", game)


main()