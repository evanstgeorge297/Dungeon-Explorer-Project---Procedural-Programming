import pickle

def save_game(player):
    with open("dungeon_save.dat", "wb") as file:
        pickle.dump(player, file)

def load_game(player):
    try:
        with open("dungeon_save.dat", "rb") as file:
            player = pickle.load(file)
    except FileNotFoundError:
        print("Error: No saved game found. Please start a new game.")
    return player

def main_menu(player):
    health = 100
    gold = 0
    rooms_explored = 0
    player.append(health)
    player.append(gold)
    player.append(rooms_explored)

    while True:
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
                explore_room(player)
            elif choice == 2:
                view_inventory(player)
            elif choice == 3:
                use_healing_potion(player)
            elif choice == 4:
                save_game(player)
            elif choice == 5:
                break
            else:
                print("\nError: Invalid choice was entered. Please try again.\n")
        except ValueError:
            print("\nError: Invalid Value - An integer must be entered here. Please try again.\n")

def explore_room(player):
    pass

def view_inventory(player):
    pass

def use_healing_potion(player):
    pass

def main():
    player = []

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
                save_game(player)
                main_menu(player)
                break
            elif choice == 2:
                player = load_game(player)
                main_menu(player)
                break
            elif choice == 3:
                break
            else:
                print("\nError: Invalid choice was entered. Please try again.\n")
        except ValueError:
            print("\nError: Invalid Value - An integer must be entered here. Please try again.\n")
    print("\nThank you for playing Dungeon Explorer! Goodbye!\n")

if __name__ == "__main__":
    main()
