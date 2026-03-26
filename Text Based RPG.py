import random

# Variables
health = 100
guardhp = 20
inventory = []

# Potion function
def potion_heal():
    global health   # allow function to modify health
    if "Potion" in inventory:
        heal = input('Do you want to use your potion to heal? (Y/N): ').upper()
        if heal == 'Y':
            health += 10
            inventory.remove("Potion")   # delete potion after use
            print(f"You healed! Health is now {health}.")
        elif heal == 'N':
            print('You chose not to heal.')
        else:
            print('Invalid choice.')
    else:
        print("You don't have a potion!")

# Game logic
user_choice = input('Do you want to go left or right? Only type in the letter (Y/N): ').lower()

if user_choice == 'y':
    print('You are greeted by Bob Larkinson and given lots of treasure!')

elif user_choice == 'n':
    print('You fall into a deep dark dungeon.\nThen you see a big guard!')
    potion = input('Luckily you found a potion... Do you want to take it? (Y/N): ').upper()
    if potion == 'Y':
        inventory.append('Potion')
        print('You now have a potion in your inventory!\nUse it wisely to heal up.')

    # Combat loop
    while health > 0 and guardhp > 0:
        user_attack = input('Do you attack or run away? (A/R): ').upper()

        if user_attack == 'A':
            damage = random.randint(1, 10)
            guardhp -= damage
            print(f'You dealt {damage} damage! Guard HP: {guardhp}')

            guarddamage = random.randint(5, 20)
            health -= guarddamage
            print(f'The guard dealt {guarddamage} damage! Your HP: {health}')

            # Ask if player wants to heal
            potion_heal()

            if guardhp <= 0:
                print('You win! You enter the dungeon and get all the goodies!')

        elif user_attack == 'R':
            print('You run away... You do not need to fight!')
            break

        if health <= 0:
            print('You lose! Try again, adventurer.')

else:
    print('You stand still until night falls... Game Over.')
                          
