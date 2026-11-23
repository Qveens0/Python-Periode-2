
print("Hello Periode 2!")

# Player
player_name = input("What is your name? ")
player_gold = 100
inventory = []

print("Welcome to the game, " + player_name + "! You have " + str(player_gold) + " gold and your inventory is empty. Good luck!")

# Shop items
items = ["Sword", "Shield", "Potion", "Bow"]

for item in items:
    print(item)


# Functions

def show_menu():
    print("\n=== Fantasy Item Shop ===")
    print("1. Buy Sword (50 gold)")
    print("2. Buy Shield (40 gold)")
    print("3. Buy Potion (20 gold)")
    print("4. Buy Bow (60 gold)")
    print("5. View Inventory")
    print("6. Exit Shop")


def show_inventory(inventory):
    print("\n========== YOUR INVENTORY ==========")

    if len(inventory) == 0:
        print("Your inventory is empty!")
    else:
        for item in inventory:
            print(item)


def can_buy(gold, price):
    if gold >= price:
        return True
    else:
        return False


def buy_item(gold, inventory, item_name, price):
    if can_buy(gold, price):
        gold -= price
        inventory.append(item_name)

        print("You bought a", item_name + "!")
        print("Remaining gold:", gold)
    else:
        print("You don't have enough gold to buy a", item_name + "!")

    return gold


# Shop menu

while True:
    show_menu()

    choice = input("What would you like to do? ")

    match choice:
        case "1":
            player_gold = buy_item(player_gold, inventory, "Sword", 50)

        case "2":
            player_gold = buy_item(player_gold, inventory, "Shield", 40)

        case "3":
            player_gold = buy_item(player_gold, inventory, "Potion", 20)

        case "4":
            player_gold = buy_item(player_gold, inventory, "Bow", 60)

        case "5":
            show_inventory(inventory)

            print("Gold:", player_gold)
            input("\nPress Enter to return to the shop...")
            continue

        case "6":
            print("\nThanks for visiting, " + player_name + "!")
            print("You have", player_gold, "gold left.")
            break

        case _:
            print("Invalid choice! Please choose 1-6.")
