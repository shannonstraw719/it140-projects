"""Module Six Milestone starter for the simplified movement prototype."""

# A dictionary for the simplified dragon text game.
# The dictionary links a room to other rooms.
rooms = {
    "Great Hall": {"south": "Bedroom"},
    "Bedroom": {"north": "Great Hall", "east": "Cellar"},
    "Cellar": {"west": "Bedroom"},
}

# Set the player's starting room.
current_room = "Great Hall"

# Continue playing until the player exits the game.
while current_room != "exit":
    print("You are currently in the", current_room)
    command = input("Enter a move command or exit: ").strip().lower()

    # Check if the player wants to exit.
    if command == "exit":
        current_room = "exit"

    # Check if the player wants to move.
    elif command.startswith("go "):
        direction = command[3:]

        # Validate the direction before moving.
        if direction in rooms[current_room]:
            current_room = rooms[current_room][direction]
        else:
            print("You cannot go that way.")

    # Handle invalid commands.
    else:
        print("Invalid command. Enter go followed by a direction or exit.")

print("Thank you for playing!")
