import pickle
import random
import sys

def save_game(player, inventory):
    with open("dungeon_save.dat", "wb") as file:
        pickle.dump(player, file)

    with open("player_inventory.dat", "wb") as file:
        pickle.dump(inventory, file)

    if player[3] >= 1:
        print("\nSuccess! Your game has sucessfully been saved!")
        while True:
                verify = input("Do you want to continue playing? (y/n): ")
                if verify.lower() == "n":
                    exit_game()
                elif verify.lower() == "y":
                    print()
                    break
                else:
                    print("\nError: Invalid choice was entered. Please try again.\n")
                
def load_game(player, inventory):
    try:
        with open("dungeon_save.dat", "rb") as file:
            player = pickle.load(file)
            print(f"\nWelcome back to Dungeon Explorer, {player[0]}!\n")
    except FileNotFoundError:
        print("Error: No saved game found. Please start a new game.\n")
        main()

    try:
        with open("player_inventory.dat", "rb") as file:
            inventory = pickle.load(file)
    except FileNotFoundError:
        print("Error: No saved inventory found. Starting with empty inventory.\n")

    return player, inventory

def exit_game():
    print("\nThank you for playing Dungeon Explorer! Goodbye!")
    sys.exit()

def main_menu(player, inventory):
    while True:
        if player[3] == 10:
            won_game(player)
            
        print("===== MAIN MENU =====")
        print(f"Player: {player[0]}")
        print(f"Health: {player[1]}")
        print(f"Gold: {player[2]}")
        print(f"Rooms Explored: {player[3]} / 10")
        print("1. Explore Next Room")
        print("2. View Inventory")
        print("3. Use Healing Potion")
        print("4. Save Game")
        print("5. Quit Game")

        try:
            choice = int(input("Enter your choice: "))
            if choice == 1:
                explore_room(player, inventory)
            elif choice == 2:
                view_inventory(player, inventory)
            elif choice == 3:
                use_healing_potion(player, inventory)
            elif choice == 4:
                save_game(player, inventory)
            elif choice == 5:
                print("\nDon't forget to save before exiting!")
                while True:
                    verify = input("Are you sure you want to quit? (y/n): ")
                    if verify.lower() == "y":
                        exit_game()
                    elif verify.lower() == "n":
                        break
                    else:
                        print("\nError: Invalid choice was entered. Please try again.\n")
            else:
                print("\nError: Invalid choice was entered. Please try again.\n")
        except ValueError:
            print("\nError: Invalid Value - An integer must be entered here. Please try again.\n")

def explore_room(player, inventory):
    room = random.randint(1, 10)

    if room == 1:
        player[3] += 1
        print("\nYou enter the next room...")
        print("You enter a dark, empty room.")
        print("There is nothing here.\n")
        main_menu(player, inventory)
    elif room >= 2 and room <= 3:
        player[3] += 1
        print("\nYou enter the next room...")
        print("You discovered a Healing Potion!")
        print("This potion has been added to your inventory.\n")
        inventory.append("Healing Potion")
        main_menu(player, inventory)
    elif room >= 4 and room <= 6:
        player[3] += 1
        treasure = random.randint(10, 30)
        player[2] += treasure
        print("\nYou enter the next room...")
        print("You discovered a treasure chest!")
        print(f"You found {treasure} gold!")
        print(f"Total Gold: {player[2]}\n")
        main_menu(player, inventory)
    elif room >= 7 and room <= 10:
        player[3] += 1
        combat(player, inventory)
        main_menu(player, inventory)

def combat(player, inventory):
    print("\nYou enter the next room...")
    monster = random.randint(1, 3)
    if monster == 1:
        monster = "Goblin"
        goblin_health = 20
        print("A Goblin appears!")
        print(f"Your Health: {player[1]}")
        print(f"Goblin Health: {goblin_health}")
        try:
            while True:
                print("1. Attack")
                print("2. Run Away")
                choice = int(input("Enter your choice: "))
                if choice == 1:
                    player_attack = random.randint(8, 15)
                    print(f"\nYou attack the Goblin for {player_attack} damage!")
                    goblin_health -= player_attack
                    if goblin_health <= 0:
                        victory(player, monster, inventory)
                        break
                    else:
                        print(f"Goblin Health: {goblin_health}")
                    goblin_attack = random.randint(3, 8)
                    print(f"The Goblin attacks you for {goblin_attack} damage!")
                    player[1] -= goblin_attack
                    if player[1] <= 0:
                        lost_game(player)
                    else:
                        print(f"Your Health: {player[1]}")
                elif choice == 2:
                    run = random.randint(1, 2)
                    print("\nYou attempt to run away...")
                    if run == 1:
                        print("Success! You were able to run away safely!")
                        print("You earned 0 gold!\n")
                        break
                    if run == 2:
                        print("You were unable to run away safely.")
                        goblin_attack = random.randint(3, 8)
                        print(f"The Goblin attacks you for {goblin_attack} damage!")
                        player[1] -= goblin_attack
                        if player[1] <= 0:
                            lost_game(player)
                        else:
                            print(f"Your Health: {player[1]}")
                else:
                    print("\nError: Invalid choice was entered. Please try again.\n")
        except ValueError:
            print("\nError: Invalid Value - An integer must be entered here. Please try again.\n")
    if monster == 2:
        monster = "Skeleton"
        skeleton_health = 30
        print("A Skeleton appears!")
        print(f"Your Health: {player[1]}")
        print(f"Skeleton Health: {skeleton_health}")
        try:
            while True:
                print("1. Attack")
                print("2. Run Away")
                choice = int(input("Enter your choice: "))
                if choice == 1:
                    player_attack = random.randint(8, 15)
                    print(f"\nYou attack the Skeleton for {player_attack} damage!")
                    skeleton_health -= player_attack
                    if skeleton_health <= 0:
                        victory(player, monster, inventory)
                        break
                    else:
                        print(f"Skeleton Health: {skeleton_health}")
                    skeleton_attack = random.randint(5, 10)
                    print(f"The Skeleton attacks you for {skeleton_attack} damage!")
                    player[1] -= skeleton_attack
                    if player[1] <= 0:
                        lost_game(player)
                    else:
                        print(f"Your Health: {player[1]}")
                elif choice == 2:
                    run = random.randint(1, 2)
                    print("\nYou attempt to run away...")
                    if run == 1:
                        print("Success! You were able to run away safely!")
                        print("You earned 0 gold!\n")
                        break
                    if run == 2:
                        print("You were unable to run away safely.")
                        skeleton_attack = random.randint(5, 10)
                        print(f"The Skeleton attacks you for {skeleton_attack} damage!")
                        player[1] -= skeleton_attack
                        if player[1] <= 0:
                            lost_game(player)
                        else:
                            print(f"Your Health: {player[1]}")
                else:
                    print("\nError: Invalid choice was entered. Please try again.\n")
        except ValueError:
            print("\nError: Invalid Value - An integer must be entered here. Please try again.\n")
    if monster == 3:
        monster = "Orc"
        orc_health = 40
        print("An Orc appears!")
        print(f"Your Health: {player[1]}")
        print(f"Orc Health: {orc_health}")
        try:
            while True:
                print("1. Attack")
                print("2. Run Away")
                choice = int(input("Enter your choice: "))
                if choice == 1:
                    player_attack = random.randint(8, 15)
                    print(f"\nYou attack the Orc for {player_attack} damage!")
                    orc_health -= player_attack
                    if orc_health <= 0:
                        victory(player, monster, inventory)
                        break
                    else:
                        print(f"Orc Health: {orc_health}")
                    orc_attack = random.randint(7, 12)
                    print(f"The Orc attacks you for {orc_attack} damage!")
                    player[1] -= orc_attack
                    if player[1] <= 0:
                        lost_game(player)
                    else:
                        print(f"Your Health: {player[1]}")
                elif choice == 2:
                    run = random.randint(1, 2)
                    print("\nYou attempt to run away...")
                    if run == 1:
                        print("Success! You were able to run away safely!")
                        print("You earned 0 gold!\n")
                        break
                    if run == 2:
                        print("You were unable to run away safely.")
                        orc_attack = random.randint(7, 12)
                        print(f"The Orc attacks you for {orc_attack} damage!")
                        player[1] -= orc_attack
                        if player[1] <= 0:
                            print("You have been defeated!\n")
                            lost_game(player)
                        else:
                            print(f"Your Health: {player[1]}")
                else:
                    print("\nError: Invalid choice was entered. Please try again.\n")
        except ValueError:
            print("\nError: Invalid Value - An integer must be entered here. Please try again.\n")            

def victory(player, monster, inventory):
    print(f"The {monster} has been defeated!")
    print("You earned 10 gold!\n")
    player[2] += 10
    main_menu(player, inventory)

def lost_game(player):
    print("You have been defeated!\n")
    print("================================")
    print("            TOO BAD!            ")
    print("================================")
    print(f"{player[0]} died trying to escape the dungeon!")
    print(f"Rooms Explored: {player[3]}")
    print(f"Total Gold: {player[2]}")
    print("You Lose!")
    
    exit_game()

def view_inventory(player, inventory):
    if len(inventory) == 0:
        print("\nThere is nothing in your inventory.")
        print("Keep exploring rooms to find an item.\n")
    else:
        print("\n===== INVENTORY =====")
        for i, item in enumerate(inventory, start=1):
            print(f"{i}. {item}")
        print(f"Total Items: {len(inventory)}\n")

def use_healing_potion(player, inventory):
    if len(inventory) == 0:
        print("\nThere are no Healing Potions in your inventory.\n")
    else:
        inventory.pop(0)
        player[1] += 25
        exceeded_health = 0
        if player[1] > 100:
            total_health = player[1]
            exceeded_health = total_health - 100
            player[1] = 100
        print("\nYou used a Healing Potion!")
        print(f"Health restored: {25 - exceeded_health}")
        print(f"Current Health: {player[1]}")
        print(f"Healing Potions Remaining: {len(inventory)}\n")

def won_game(player):
    print("As you find your way out of the 10th and final room, you see the exit.")
    print("The bright light is blinding.\n")
    print("================================")
    print("        CONGRATULATIONS!        ")
    print("================================")
    print(f"{player[0]} has escaped the dungeon!")
    print(f"Rooms Explored: {player[3]}")
    print(f"Remaining Health: {player[1]}")
    print(f"Total Gold: {player[2]}")
    print("You Win!")

    exit_game()

def main():
    player = []
    inventory = []

    while True:
        print("===== DUNGEON EXPLORER =====")
        print("1. New Game")
        print("2. Load Game")
        print("3. Exit")

        try:
            choice = int(input("Enter your choice: "))
            if choice == 1:
                name = input("\nEnter your name: ")
                print(f"Welcome to Dungeon Explorer, {name}!")
                print("You must survive 10 rooms to escape!\n")
                player.append(name)
                health = 100
                gold = 0
                rooms_explored = 0
                player.append(health)
                player.append(gold)
                player.append(rooms_explored)
                save_game(player, inventory)
                main_menu(player, inventory)
                break
            elif choice == 2:
                player, inventory = load_game(player, inventory)
                main_menu(player, inventory)
                break
            elif choice == 3:
                exit_game()
            else:
                print("\nError: Invalid choice was entered. Please try again.\n")
        except ValueError:
            print("\nError: Invalid Value - An integer must be entered here. Please try again.\n")

if __name__ == "__main__":
    main()
