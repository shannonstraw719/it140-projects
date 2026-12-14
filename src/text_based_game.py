"""Project Two starter for the student's text-based adventure game."""

# TODO: Add the full-name comment required by Project Two directions.
# Shannon Straw (Sam)
# IT 140 - Project 2
# Escape from Blackwood Manor

def show_instructions():
    """Display the game objective and available commands."""
    print("Escape from Blackwood Manor")
    print("Collect all 6 enchanted items to break the curse.")
    print("Avoid the Shadow Keeper until all items are collected.")
    print("Move commands: go north, go south, go east, go west")
    print("Collect items: get item name")
    print("--------------------------------")


def show_status(current_room, inventory, rooms):
    """Display the player's current game status."""
    print("You are in the", current_room)
    print("Inventory:", inventory)

    if "item" in rooms[current_room]:
        print("You see a", rooms[current_room]["item"])

    print("--------------------------------")


def main():
    """Run the main gameplay loop."""
    # TODO: Create the full room/item dictionary from your Project One map.
    # Dictionary connecting rooms and their items.
    rooms = {
        "Entrance Hall": {
            "north": "Library",
            "south": "Greenhouse",
            "east": "Bedroom",
            "west": "Kitchen"
        },
        "Library": {
            "south": "Entrance Hall",
            "item": "Ancient Spellbook"
        },
        "Kitchen": {
            "east": "Entrance Hall",
            "south": "Storage Room",
            "item": "Lantern"
        },
        "Bedroom": {
            "west": "Entrance Hall",
            "south": "Study",
            "east": "Ritual Chamber",
            "item": "Protective Amulet"
        },
        "Storage Room": {
            "north": "Kitchen",
            "item": "Silver Key"
        },
        "Greenhouse": {
            "north": "Entrance Hall",
            "item": "Sacred Crystal"
        },
        "Study": {
            "north": "Bedroom",
            "item": "Ritual Dagger"
        },
        "Ritual Chamber": {
            "west": "Bedroom"
        }
    }
    # Set the player's starting room.
    current_room = "Entrance Hall"

    # Initialize an empty inventory.
    inventory = []

    show_instructions()

    # Continue playing until the player encounters the villain.
    while current_room != "Ritual Chamber":
        show_status(current_room, inventory, rooms)
        command = input("Enter your move: ").strip().lower()

        # Handle movement commands.
        if command.startswith("go "):
            direction = command[3:].strip()

            if direction in ("north", "south", "east", "west"):
                if direction in rooms[current_room]:
                    current_room = rooms[current_room][direction]
                else:
                    print("You cannot go that way.")
            else:
                print("Invalid direction.")

        # Handle item collection commands.
        elif command.startswith("get "):
            requested_item = command[4:].strip()

            if "item" in rooms[current_room]:
                room_item = rooms[current_room]["item"]

                if requested_item == room_item.lower():
                    inventory.append(room_item)
                    del rooms[current_room]["item"]
                    print("You collected the", room_item)
                else:
                    print("That item is not in this room.")
            else:
                print("There is no item to collect in this room.")

        # Handle invalid commands.
        else:
            print("Invalid command. Use go direction or get item name.")

    # Determine whether the player won or lost.
    if len(inventory) == 6:
        print("Congratulations! You collected all six enchanted items!")
        print("You defeated the Shadow Keeper and broke the curse.")
        print("You escaped Blackwood Manor!")
    else:
        print("The Shadow Keeper has caught you!")
        print("You did not collect all six enchanted items.")
        print("GAME OVER!")

    print("Thank you for playing!")


if __name__ == "__main__":
    main()