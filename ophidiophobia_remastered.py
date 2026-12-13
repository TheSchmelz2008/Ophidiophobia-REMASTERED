import os
import sys
import random
import json
import time
from pathlib import Path
if not os.path.exists("C:\\Ophidiophobia_REMASTERED\\"):
    os.system("mkdir C:\\Ophidiophobia_REMASTERED\\")
if not os.path.exists("C:\\Ophidiophobia_REMASTERED\\saves\\"):
    os.system("mkdir C:\\Ophidiophobia_REMASTERED\\saves\\")
if not os.path.exists("C:\\Ophidiophobia_REMASTERED\\saves\\main.json"):
    with open("C:\\Ophidiophobia_REMASTERED\\saves\\main.json", "x") as file:
        file.write("")
file_path = Path("C:\\Ophidiophobia_REMASTERED\\saves\\main.json")
os.system("color 0a")
os.system("title Ophidiophobia REMASTERED")
def clear():
    os.system("cls")
def key():
    os.system("pause >nul")
SAVE_PATH = "C:\\Ophidiophobia_REMASTERED\\saves\\main.json"
def save_game():
  save_data = {
      "player_name": name,
      "partner_name": partnername,
      "health": health,
      "level": level,
      "inventory": [inv0, inv1, inv2, inv3],
  }
  with open(SAVE_PATH, "w") as file:
    json.dump(save_data, file, indent=4)
def load_game():
  global name, partnername, health, attack, level, inv0, inv1, inv2, inv3, enemyhealth

  try:
    with open(SAVE_PATH, "r") as file:
      data = json.load(file)
    name = data["player_name"]
    partnername = data["partner_name"]
    health = data["health"]
    level = data["level"]
    inv0, inv1, inv2, inv3 = data["inventory"]
    enemyhealth = 35
    levels = {
        1: level1,
        2: level2,
        3: level3,
        4: level4,
        5: level5a,
        6: level6,
        7: level7,
        8: level8,
        9: level9
    }

    clear()
    print(f"Save loaded! Welcome back, {name}.")
    key()
    if level in levels:
      levels[level]()
    else:
      print("Error: Invalid level in save file.")
      key()
      mainmenu()

  except (FileNotFoundError, json.JSONDecodeError, KeyError):
    clear()
    print("No valid save file found! Please start a New File first.")
    key()
    mainmenu()
def inventory():
    global health, inv2, inv0, inv1, inv3, level, enemyhealth
    clear()
    print("0 - BACK TO GAME")
    if inv0 == 1:
        print("1 - Sword")
    if inv0 == 2:
        print("1 - Dagger")
    if inv0 == 3:
        print("1 - Baseball Bat")
    if inv0 == 4:
        print("1 - Throwing Knife")
    if inv0 == 5:
        print("1 - Axe (Basic)")
    if inv1 == 1:
        print("2 - Rope")
    if inv1 == 2:
        print("2 - Rusty Key")
    if inv2 == 1:
        print("3 - Health Kit")
    if inv2 == 2:
        print("3 - RNG Loot")
    if inv2 == 3:
        print("3 - Health Kit+")
    if inv3 >= 1:
        print(f"4 - {inv3}x Wood")
    choice = input()
    if choice == "0":
        if level == 1:
            level1()
        if level == 2:
            level2()
        if level == 3:
            level3true()
        if level == 4:
            level4()
        if level == 5:
            level5battle()
        if level == 6:
            level6()
        if level == 7:
            level7()
        if level == 8:
            level8()
        if level == 9:
            level9()
    if choice == "1":
        print("You can only use this item in attacks!")
        key()
    if choice == "3":
        if inv2 == 1:
            health = health + 20
            inv2 = 0
        if inv2 == 3:
            health = 100
            inv2 = 0
        if inv2 == 2:
            clear()
            print("What kind of loot would you like?")
            print("1 - Primary Items")
            print("2 - Third Items")
            choice = input()
            if choice == "1":
                inv0 = random.randint(1,3)
                if inv0 == 1:
                    clear()
                    print("You found a sword!")
                    print("STATS:")
                    print("Common, 2/10 Rarity")
                    print("12 Damage")
                    key()
                if inv0 == 2:
                    clear()
                    print("You found a dagger!")
                    print("STATS:")
                    print("Uncommon, 4/10 Rarity")
                    print("17 Damage")
                    key()
                if inv0 == 3:
                    print("You found a baseball bat!")
                    print("STATS:")
                    print("Common, 3/10 Rarity")
                    print("14 Damage")
                    key()
                inv2 = 0
            if choice == "2":
                inv2 = random.randint(1,2)
                if inv2 == 1:
                    print("You found a Health Kit! '+15 Health at any time' says the label.")
                    print("STATS:")
                    print("Uncommon, 3/10 Rarity")
                    print("0 Damage")
                    key()
                if inv2 == 2:
                    print("You found an RNG Loot!")
                    print("Any weapon/item at any time.")
                    print("STATS:")
                    print("Common, 2/10 Rarity")
                    print("0 Damage")
                    key()
        if not inv2 == 2:
            inv2 == 0
    if choice == "2":
        if inv1 == 1:
            clear()
            print("You begin climbing the mountain.")
            print("You trip off a rock, do you survive?")
            rng = random.randint(1, 4)
            if rng == 3:
                clear()
                print(f"{name} has tripped!")
                print("-30 Health")
                health = health - 30
                key()
                level3true()
            else:
                clear()
                print("You survived!")
                key()
                clear()
                print("You can grab one rock next.")
                print("1 - Top Left Rock")
                print("2 - Right Rock")
                print("3 - Restart On A New Side")
                choice = input()
                if choice == "2":
                    clear()
                    print("You made it")
                    key()
                    inv1 = 0
                    level = 4
                    enemyhealth = 50
                    level4()
                else:
                    clear()
                    print("You tripped!")
                    print("-15 Health")
                    health = health - 15
                    key()
                    level3true()
        if inv1 == 2:
            clear()
            print("The key's label is difficult to read, but you can make out '0220'.")
            key()
            inventory()
    if choice == "4":
        clear()
        if inv3 <= 59:
            needed = 135 - inv3
            print(f"You need {needed}x Wood.")
            key()
            inventory()
        if inv3 >= 60:
            print("Press enter to build the raft.")
            key()
            inv3 = inv3 - 135
            clear()
            print("Well, that's all. Back to reality.")
            time.sleep(1)
            clear()
            print("CREDITS:")
            time.sleep(0.5)
            print("SchmelzWare Game Studio 2026")
            time.sleep(0.5)
            print("Remastered from: Ophidiophobia.bat 2025")
            time.sleep(0.5)
            print("Coded by: TheSchmelz")
            key()
            sys.exit()
def playerstats():
    print(f"Health: {health}")
    print(f"Primary Weapon: {inv0}")
def level9():
    clear()
    print("When you've hit 135, select 4 in Inventory.")
    global inv3, inv2, health
    print("1 - Forest")
    print("2 - Swamp")
    print("3 - Beach")
    print("4 - Inventory")
    print("5 - Save Game")
    print(f"Health: {health}")
    print(f"{inv3}/135 Wood")
    choice = input()
    if choice == "4":
        inventory()
    if choice == "5":
        save_game()
        level9()
    if choice == "3":
        clear()
        print("Which palm do you aim?")
        print("1")
        print("2")
        print("3")
        choice = input()
        if choice == "1":
            temporary = random.randint(1, 4)
            if temporary == 2:
                clear()
                print("A scorpion attacked you! -5 Health")
                print("On the bright side, you got 7x Wood.")
                health = health - 5
                inv3 = inv3 + 7
                key()
                save_game()
                level9()
            else:
                clear()
                print("You got 9x Wood!")
                inv3 = inv3 + 9
                key()
                save_game()
                level9()
        if choice == "2":
            temporary = random.randint(1, 5)
            if temporary == 3:
                clear()
                print("A scorpion attacked you! -6 Health")
                print("On the bright side, you got 8 Wood.")
                health = health - 6
                inv3 = inv3 + 8
                key()
                save_game()
                level9()
            else:
                clear()
                print("You got 10 Wood!")
                inv3 = inv3 + 10
                key()
                save_game()
                level9()
        if choice == "3":
            temporary = random.randint(1, 3)
            if temporary == 4:
                clear()
                print("A scorpion attacked you! -4 Health")
                print("On the bright side, you got 9 Wood")
                health = health - 4
                inv3 = inv3 + 9
                key()
                save_game()
                level9()
            else:
                clear()
                print("You got 11 Wood!")
                inv3 = inv3 + 11
                key()
                save_game()
                level9()
        temporary = random.randint(1, 4)
        if temporary == 3:
            clear()
            print("You found an RNG Loot!")
            print("Any weapon/item at any time.")
            print("STATS:")
            print("Common, 2/10 Rarity")
            print("0 Damage")
            print("1 - Keep")
            print("2 - Give Up")
            choice = input()
            if choice == "2":
                level9()
            if choice == "1":
                inv2 = 2
                level9()
            level9()
        level9()
    if choice == "2":
        clear()
        print("Which spot do you aim?")
        print("1")
        print("2")
        print("3")
        choice = input()
        if choice == "1":
            temporary = random.randint(1, 4)
            if temporary == 2:
                clear()
                print("A crocodile attacked you! -12 Health")
                print("On the bright side, you got 5x Wood.")
                health = health - 12
                inv3 = inv3 + 5
                key()
                save_game()
                level9()
            else:
                clear()
                print("You got 7x Wood!")
                inv3 = inv3 + 7
                key()
                save_game()
                level9()
        if choice == "2":
            temporary = random.randint(1, 5)
            if temporary == 3:
                clear()
                print("A crocodile attacked you! -9 Health")
                print("On the bright side, you got 9 Wood.")
                health = health - 9
                inv3 = inv3 + 9
                key()
                save_game()
                level9()
            else:
                clear()
                print("You got 11 Wood!")
                inv3 = inv3 + 11
                key()
                save_game()
                level9()
        if choice == "3":
            temporary = random.randint(1, 3)
            if temporary == 4:
                clear()
                print("A crocodile attacked you! -10 Health")
                print("On the bright side, you got 8 Wood")
                health = health - 10
                inv3 = inv3 + 8
                key()
                save_game()
                level9()
            else:
                clear()
                print("You got 10 Wood!")
                inv3 = inv3 + 10
                key()
                save_game()
                level9()
        temporary = random.randint(1, 4)
        if temporary == 3:
            clear()
            print("You found an RNG Loot!")
            print("Any weapon/item at any time.")
            print("STATS:")
            print("Common, 2/10 Rarity")
            print("0 Damage")
            print("1 - Keep")
            print("2 - Give Up")
            choice = input()
            if choice == "2":
                level9()
            if choice == "1":
                inv2 = 2
                level9()
            level9()
        level9()
    if choice == "1":
        clear()
        print("Which tree do you aim?")
        print("1")
        print("2")
        print("3")
        choice = input()
        if choice == "1":
            temporary = random.randint(1, 4)
            if temporary == 2:
                clear()
                print("A spider attacked you! -4 Health")
                print("On the bright side, you got 7x Wood.")
                health = health - 4
                inv3 = inv3 + 7
                key()
                save_game()
                level9()
            else:
                clear()
                print("You got 9x Wood!")
                inv3 = inv3 + 9
                key()
                save_game()
                level9()
        if choice == "2":
            temporary = random.randint(1, 5)
            if temporary == 3:
                clear()
                print("A spider attacked you! -6 Health")
                print("On the bright side, you got 9 Wood.")
                health = health - 6
                inv3 = inv3 + 9
                key()
                save_game()
                level9()
            else:
                clear()
                print("You got 11 Wood!")
                inv3 = inv3 + 11
                key()
                save_game()
                level9()
        if choice == "3":
            temporary = random.randint(1, 3)
            if temporary == 4:
                clear()
                print("A tiger attacked you! -12 Health")
                print("On the bright side, you got 8 Wood")
                health = health - 12
                inv3 = inv3 + 8
                key()
                save_game()
                level9()
            else:
                clear()
                print("You got 10 Wood!")
                inv3 = inv3 + 10
                key()
                save_game()
                level9()
        temporary = random.randint(1, 4)
        if temporary == 3:
            clear()
            print("You found an RNG Loot!")
            print("Any weapon/item at any time.")
            print("STATS:")
            print("Common, 2/10 Rarity")
            print("0 Damage")
            print("1 - Keep")
            print("2 - Give Up")
            choice = input()
            if choice == "2":
                level9()
            if choice == "1":
                inv2 = 2
                level9()
            level9()
        level9()
    level9()
def level8():
    global inv3, level, inv0
    clear()
    print(f"{partnername}: It seems we've done enough hard work here.")
    print(f"{partnername}: Now, we need 60x wood to build a raft and escape.")
    key()
    clear()
    print(f"{partnername}: When we have enough, go to your inventory and select the wood.")
    key()
    inv3 = 10
    print("You have gotten 10x Wood!")
    print("Go to areas like the forest to chop wood.")
    key()
    clear()
    print("You found a Basic Axe!")
    print("STATS:")
    print("Epic, 5/10 Rarity")
    print("0 Damage")
    key()
    inv0 = 5
    level = 9
    save_game()
    level9()
def level7():
    global inv2
    global inv1
    global level
    clear()
    print("You approach a Lighthouse on the shore that you read about in the documents.")
    print("It's labeled '0220', locked with a key.")
    print(f"{partnername}: Hey, didn't we find the [Rusty Key]?")
    print("Try going to attack, and then Rusty Key!")
    print("1 - Attack")
    print("2 - Inventory")
    print("3 - Stats")
    print("4 - Save Game")
    choice = input()
    if choice == "4":
        save_game()
    if choice == "3":
        playerstats()
        key()
    if choice == "2":
        inventory()
    if choice == "1":
        clear()
        if inv1 == 2:
            print("1 - Rusty Key")
        print("2 - Back")
        choice = input()
        if choice == "2":
            level7()
        if choice == "1":
            clear()
            inv1 = 0
            print("The door opens flawlessly.")
            key()
            print("You can send one message to the outside world, and recieve one later.")
            msg = input()
            print("Press enter to reveal your loot!")
            key()
            clear()
            print("You found a Health Kit+! 'Refill Health at any time' says the label.")
            print("STATS:")
            print("Epic, 5/10 Rarity")
            print("0 Damage")
            print("1 - Keep")
            print("2 - Give Up")
            choice = input()
            if choice == "1":
                inv2 = 3
            else:
                print()
            level = 8
            save_game()
            level8()
def level6():
    global inv2
    global inv0
    global health
    global level
    clear()
    print("You meet a strange old merchant on your journey.")
    print("1 - Trade Slot 3 Item for RNG Loot Bag")
    print("2 - Trade Primary Weapon for a random chance of a new one")
    print("3 - Trade Slot 3 Item for 20 Health")
    print("4 - Leave")
    choice = input()
    if choice == "1":
        if inv2 >= 1:
            inv2 = 0
            inv2 = 2
            save_game()
            print("Trade Complete!")
            key()
            level6()
        print("No Slot 3 Item!")
        key()
        level6()
    if choice == "3":
        if inv2 >= 1:
            inv2 = 0
            health = health + 20
            save_game()
            print("Trade Complete!")
            key()
            level6()
        print("No Slot 3 Item!")
        key()
        level6()
    if choice == "2":
        inv0 = 0
        temporary = random.randint(1, 3)
        if temporary == 1:
            inv0 = 1
            clear()
            print("You found a sword!")
            print("STATS:")
            print("Common, 2/10 Rarity")
            print("12 Damage")
            key()
            level6()
        if temporary == 2:
            inv0 = 2
            clear()
            print("You found a dagger!")
            print("STATS:")
            print("Uncommon, 4/10 Rarity")
            print("17 Damage")
            key()
            level6()
        if temporary == 3:
            inv0 = 3
            clear()
            print("You found a baseball bat!")
            print("STATS:")
            print("Common, 3/10 Rarity")
            print("14 Damage")
            key()
            level6()
    if choice == "4":
        level = 7
        save_game()
        level7()
    level6()
            
def level5battle():
    global enemyhealth
    global level
    global health
    global inv2
    if health <= 0:
        clear()
        level = 3
        inv2 = 0
        save_game()
        print(f"{name} has died!")
        print("Set 2 Levels back and erased Inventory slot 3.")
        key()
        mainmenu()
    if enemyhealth <= 0:
        clear()
        level = 6
        save_game()
        print("Congrats! You killed the tarantulas.")
        key()
        level6()
    clear()
    print(f"Tarantulas Health: {enemyhealth}")
    print("1 - Attack")
    print("2 - Inventory")
    print("3 - Stats")
    print("4 - Save Game")
    choice = input()
    if choice == "4":
        save_game()
    if choice == "3":
        playerstats()
        key()
    if choice == "2":
        inventory()
    if choice == "1":
        clear()
        if inv0 == 1:
            print("1 - Use Sword")
        if inv0 == 2:
            print("1 - Use Dagger")
        if inv0 == 3:
            print("1 - Use Baseball Bat")
        if inv0 == 4:
            print("1 - Use Throwing Knife")
        print("2 - Back")
        choice = input()
        if choice == "2":
            level5battle()
        if choice == "1":
            clear()
            if inv0 == 1:
                criticalrng = random.randint(1, 3)
                if criticalrng == 2:
                    print("Critical! 15 Damage")
                    enemyhealth = enemyhealth - 15
                    temporary = random.randint(5, 20)
                    print(f"Unfortunately, you were mauled in the process. -{temporary} Health.")
                    health = health - temporary
                    key()
                    level5battle()
                else:
                    print("12 Damage")
                    enemyhealth = enemyhealth - 12
                    key()
                    level5battle()
            if inv0 == 2:
                criticalrng = random.randint(1, 3)
                if criticalrng == 2:
                    print("Critical! 21 Damage")
                    enemyhealth = enemyhealth - 21
                    temporary = random.randint(5, 20)
                    print(f"Unfortunately, you were mauled in the process. -{temporary} Health.")
                    health = health - temporary
                    key()
                    level5battle()
                else:
                    print("17 Damage")
                    enemyhealth = enemyhealth - 17
                    key()
                    level5battle()
            if inv0 == 3:
                criticalrng = random.randint(1, 3)
                if criticalrng == 2:
                    print("Critical! 16 Damage")
                    enemyhealth = enemyhealth - 16
                    temporary = random.randint(5, 20)
                    print(f"Unfortunately, you were mauled in the process. -{temporary} Health.")
                    health = health - temporary
                    key()
                    level5battle()
                else:
                    print("14 Damage")
                    enemyhealth = enemyhealth - 14
                    key()
                    level5battle()
            if inv0 == 4:
                criticalrng = random.randint(1, 3)
                if criticalrng == 2:
                    clear()
                    print("Critical! -27 Health.")
                    enemyhealth = enemyhealth - 27
                    print("Unfortunately, you got mauled in the process.")
                    temporary = random.randint(5, 20)
                    health = health - temporary
                    print(f"Colony Health: {enemyhealth}")
                    key()
                    level5battle()
                else:
                    clear()
                    print("-24 Health")
                    enemyhealth = enemyhealth - 24
                    print(f"Colony Health: {enemyhealth}")
                    key()
                    level5battle()
def level5true():
    global enemyhealth
    clear()
    print("Which Document Do You Want to Explore?")
    print("1 - The Origin")
    print("2 - Survivors")
    print("3 - The Lighthouse")
    print("4 - Leave The Facility")
    choice = input()
    if choice == "1":
        clear()
        print("'In 1906, this very island was settled by 2 men in hopes to find valuable resources.")
        print("Though not finding what they wanted, they were both trapped on the island, 1 survived and built a raft,")
        print(f"yet the other one was found dead on a beach. The newest activity was recorded in this very year 2026,\nwhere a man supposedly identified {partnername} was too stranded.'")
        key()
        print(f"{partnername}: Hey! That's me!")
        key()
        level5true()
    if choice == "2":
        clear()
        print("'A total of 29 people have been stuck on the island, it is no vacation spot. Apparently, 14 made it out alive and the others didn't.")
        print("It's a harsh place, very few photos exist. The latest captured evidence of human life was 2011.'")
        key()
        level5true()
    if choice == "3":
        clear()
        print("'The only glimpse of the outside world is a lighthouse off the coast. It wsa used as a messenger for decades.")
        print("But, gathering information, it's confirmed the only way in is an old key that has been lost for years.'")
        key()
        print(f"{partnername}: Hey, wait, are they talking about the [Rusty Key] I gave you?")
        key()
        level5true()
    if choice == "4":
        clear()
        print("As you begin to walk to the door, a colony of tarantulas hangs down in your face!")
        key()
        enemyhealth = 45
        level5battle()
def level5b():
    global inv0
    temporary = random.randint(1, 5)
    clear()
    if temporary == 2:
        print("You found a Throwing Knife!")
        print("STATS:")
        print("Epic, 6/10 Rarity")
        print("24 Damage")
        key()
        clear()
        print("Would you like to keep it?")
        print("1 - Yes")
        print("2 - No")
        choice = input()
        if choice == "2":
            level5true()
        if choice == "1":
            inv0 == 4
            save_game()
            level5true()
        level5true()
    level5true()
def level5a():
    save_game()
    clear()
    print("You come across an abandoned facility.")
    print(f"{partnername}: Hmm, a letter-lock and a document on the floor.")
    print("To re(s)pond to the po(u)ring (r)ain on the island, just one so sa(v)vy to help.\n(I)n many perspecti(v)es, (a)s funny enough, enough to (l)augh-")
    print("The note was cut off.")
    choice = input("Code: ")
    choice = choice.lower()
    if choice == "survival":
        clear()
        print("The lock slips off quickly.")
        print(f"{partnername}: Let's go in!")
        key()
        level5b()
    else:
        clear()
        print(f"{partnername}: Aw man, {name}, you can do better!")
        key()
        level5a()
def level4():
    global health
    global enemyhealth
    global level
    global inv2
    global inv1
    save_game()
    if health <= 0:
        clear()
        level = 3
        save_game()
        print(f"{name} has died!")
        print("Set 1 Level back.")
        key()
        mainmenu()
    if enemyhealth <= 0:
        clear()
        print("You have killed the bear!")
        level = 5
        inv2 = 2
        key()
        clear()
        print("You have found a [Rusty Key]!")
        inv1 = 2
        print(f"{partnername}: Hey, I put an RNG Loot Bag in your inventory if you'd like to use it!")
        inv2 = 2
        key()
        level5a()
    clear()
    print(f"{partnername}: IS THAT A BEAR?!")
    print("1 - Attack")
    print("2 - Inventory")
    print("3 - Stats")
    print("4 - Save Game")
    print(f"Bear Health: {enemyhealth}")
    choice = input()
    if choice == "4":
        save_game()
    if choice == "3":
        playerstats()
        key()
    if choice == "2":
        inventory()
    if choice == "1":
        clear()
        if inv0 == 1:
            print("1 - Use Sword")
        if inv0 == 2:
            print("1 - Use Dagger")
        if inv0 == 3:
            print("1 - Use Baseball Bat")
        if inv0 == 4:
            print("2 - Use Throwing Knife")
        print("2 - Back")
        choice = input()
        if choice == "2":
            level4()
        if choice == "1":
            clear()
            if inv0 == 1:
                criticalrng = random.randint(1, 3)
                if criticalrng == 2:
                    print("Critical! 15 Damage")
                    enemyhealth = enemyhealth - 15
                    temporary = random.randint(5, 20)
                    print(f"Unfortunately, you were mauled in the process. -{temporary} Health.")
                    health = health - temporary
                    key()
                    level4()
                else:
                    print("12 Damage")
                    enemyhealth = enemyhealth - 12
                    key()
                    level4()
            if inv0 == 2:
                criticalrng = random.randint(1, 3)
                if criticalrng == 2:
                    print("Critical! 21 Damage")
                    enemyhealth = enemyhealth - 21
                    temporary = random.randint(5, 20)
                    print(f"Unfortunately, you were mauled in the process. -{temporary} Health.")
                    health = health - temporary
                    key()
                    level4()
                else:
                    print("17 Damage")
                    enemyhealth = enemyhealth - 17
                    key()
                    level4()
            if inv0 == 3:
                criticalrng = random.randint(1, 3)
                if criticalrng == 2:
                    print("Critical! 16 Damage")
                    enemyhealth = enemyhealth - 16
                    temporary = random.randint(5, 20)
                    print(f"Unfortunately, you were mauled in the process. -{temporary} Health.")
                    health = health - temporary
                    key()
                    level4()
                else:
                    print("14 Damage")
                    enemyhealth = enemyhealth - 14
                    key()
                    level4()
            if inv0 == 4:
                criticalrng = random.randint(1, 3)
                if criticalrng == 2:
                    clear()
                    print("Critical! -27 Health.")
                    enemyhealth = enemyhealth - 27
                    print("Unfortunately, you got mauled in the process.")
                    temporary = random.randint(5, 20)
                    health = health - temporary
                    print(f"Bear Health: {enemyhealth}")
                    key()
                    level4()
                else:
                    clear()
                    print("-24 Health")
                    enemyhealth = enemyhealth - 24
                    print(f"Bear Health: {enemyhealth}")
                    key()
                    level4()
    level4()
def level3true():
    global level
    if health <= 0:
        clear()
        level = 2
        save_game()
        print(f"{name} has died!")
        print("Set 1 Level back.")
        key()
        mainmenu()
    clear()
    print(f"{partnername}: Whenever you're ready, take your rope from your inventory and scale the mountain.")
    print("1 - Attack")
    print("2 - Inventory")
    print("3 - Stats")
    print("4 - Save Game")
    choice = input()
    if choice == "1":
        clear()
        print("Rude D:")
        key()
    if choice == "2":
        inventory()
    if choice == "3":
        playerstats()
        key()
    if choice == "4":
        save_game()
    level3true()
        
def level3():
    save_game()
    global inv1
    clear()
    print(f"{partnername}: It seems we must climb this deadly mountain manually.")
    key()
    print(f"{partnername}: Here, take a rope in your second slot.")
    inv1 = 1
    key()
    level3true()
def level2():
    global enemyhealth, health
    global inv2
    global level
    clear()
    if health <= 0:
        clear()
        level = 1
        save_game()
        print(f"{name} has died!")
        print("Set 1 level back.")
        key()
        mainmenu()
    if enemyhealth <= 0:
        clear()
        print(f"You and {partnername} have defeated the snake!")
        level = 3
        print(f"{partnername}: Hey, see that treasure chest over there?")
        key()
        clear()
        print("Press enter to reveal your loot!")
        key()
        inv2 = random.randint(1, 2)
        if inv2 == 2:
            clear()
            print("You found an RNG Loot!")
            print("Any weapon/item at any time.")
            print("STATS:")
            print("Common, 2/10 Rarity")
            print("0 Damage")
            key()
            level3()
        if inv2 == 1:
            clear()
            print("You found a Health Kit! '+15 Health at any time' says the label.")
            print("STATS:")
            print("Uncommon, 3/10 Rarity")
            print("0 Damage")
            key()
            level3()
    print("The snake extends from the pile and ends up being as tall as you.")
    print("You identify it as highly venomous and life-threatening!")
    print("1 - Attack")
    print("2 - Inventory")
    print("3 - Stats")
    print("4 - Save Game")
    print(f"SNAKE HEALTH: {enemyhealth}")
    choice = input()
    if choice == "2":
        inventory()
        level2()
    if choice == "3":
        playerstats()
        key()
        level2()
    if choice == "4":
        print("Saving...")
        save_game()
        print("Save Complete!")
        key()
        level2()
    if choice == "1":
        clear()
        if inv0 == 1:
            print("1 - Use Sword")
        if inv0 == 2:
            print("1 - Use Dagger")
        if inv0 == 3:
            print("1 - Use Baseball Hat")
        if inv0 == 4:
            print("1 - Use Throwing Knife")
        print("2 - Back")
        choice = input()
        if choice == "2":
            level2()
        if choice == "1":
            if inv0 == 1:
                criticalrng = random.randint(1, 3)
                if criticalrng == 2:
                    clear()
                    print("Critical! -16 Health")
                    enemyhealth = enemyhealth - 16
                    print("You were able to stab the snake difficultly!")
                    print("Unfortunately, you got injected with venom in the process.")
                    health = health - 8
                    print(f"Snake Health: {enemyhealth}")
                    key()
                    level2()
                else:
                    clear()
                    print("-13 Health")
                    enemyhealth = enemyhealth - 13
                    print("You ended up slicing the snake with ease!")
                    print("Unfortunately, you got injected with venom in the process.")
                    health = health - 8
                    print(f"Snake Health: {enemyhealth}")
                    key()
                    level2()
            if inv0 == 2:
                criticalrng = random.randint(1, 3)
                if criticalrng == 2:
                    clear()
                    print("Critical! -22 Health")
                    enemyhealth = enemyhealth - 22
                    print("The dagger goes straight into the snake!")
                    print("Unfortunately, you got injected with venom in the process.")
                    health = health - 8
                    print(f"Snake Health: {enemyhealth}")
                    key()
                    level2()
                else:
                    clear()
                    print("-17 Health")
                    enemyhealth = enemyhealth - 17
                    print("The dagger rolls clean in and does a lot of damage!")
                    print("Unfortunately, you got injected with venom in the process.")
                    health = health - 8
                    print(f"Snake Health: {enemyhealth}")
                    key()
                    level2()
            if inv0 == 3:
                criticalrng = random.randint(1, 3)
                if criticalrng == 2:
                    clear()
                    print("Critical! -17 Health")
                    enemyhealth = enemyhealth - 17
                    print("You drive the bat straight into the middle fot the snake!")
                    print("Unfortunately, you got injected with venom in the process.")
                    health = health - 8
                    print(f"Snake Health: {enemyhealth}")
                    key()
                    level2()
                else:
                    clear()
                    print("-17 Health")
                    enemyhealth = enemyhealth - 14
                    print("The bat swings just in place!")
                    print("Unfortunately, you got injected with venom in the process.")
                    health = health - 8
                    print(f"Snake Health: {enemyhealth}")
                    key()
                    level2()
            if inv0 == 4:
                criticalrng = random.randint(1, 3)
                if criticalrng == 2:
                    clear()
                    print("Critical! -27 Health.")
                    enemyhealth = enemyhealth - 27
                    print("Unfortunately, you got injected with venom in the process.")
                    health = health - 8
                    print(f"Snake Health: {enemyhealth}")
                    key()
                    level2()
                else:
                    clear()
                    print("-24 Health")
                    enemyhealth = enemyhealth - 24
                    print(f"Snake Health: {enemyhealth}")
                    key()
                    level2()
    level2()

def level1():
    global level
    global partnername
    global health
    clear()
    print("You meet the only other person on the island.")
    key()
    print("Hi, my name is... well I was hoping you could help me with that.")
    print("I've been here for weeks, what would you want to call me?")
    partnername = input()
    print(f"Okay okay let's restart, hi I'm {partnername}!")
    print("What's your name?")
    print(f"Oh, {name}!")
    key()
    clear()
    print("Want a handy little feature?")
    key()
    print("You can save your game at any point with the menu!")
    print("Then, the next time you play, select option 2 when you start.")
    key()
    clear()
    print("Would you like me to save your game now?")
    print("1 - Sure!")
    print("2 - Ehh...")
    choice = input()
    if choice == "1":
        clear()
        print("Very well then! I'm on it, press any key to continue.")
        key()
        print("Saving...")
        save_game()
        print("Save complete!")
        key()
    elif choice == "2":
        clear()
        print("Sorry, but I insist, press any key to continue.")
        key()
        print("Saving...")
        save_game()
        print("Save Complete!")
        key()
    else:
        clear()
        print("Saving...")
        save_game()
        print("Save Complete!")
    clear()
    print("One more thing, open your inventory in any level for weapons, etc!")
    print("Let's try it out now, enter '2' and let it show your items!")
    print("2 - Inventory")
    choice = input()
    inventory()
    key()
    clear()
    health = 100
    print("Well done! I noticed your health was low, so I've refilled it to 100.")
    print("At any point, you can check your 'stats' for your character!")
    print("Enter 3, see you there.")
    print("3 - Stats")
    choice = input()
    playerstats()
    print("Good work!")
    key()
    clear()
    print("Hey is that.. a snake?")
    key()
    global enemyhealth
    enemyhealth = 35
    level = 2
    level2()
def mainmenu():
    clear()
    print("=================")
    print("= Ophidiophobia =")
    print("=  REMASTERED   =")
    print("=================")
    print("1 - New File")
    print("2 - Load File")
    print("3 - Exit")
    choice = input()
    if choice == "1":
        clear()
        print("WARNING: Creating a new file will erase all save data!")
        print("Type 'I accept' below to continue.")
        print("Type 'No' to go back to the main menu.")
        accept = input()
        def start():
            global name
            global equipped
            global health
            global level
            global inv0
            global inv1
            global inv2
            global inv3
            inv3 = 0
            partnername = ""
            equipped = ""
            inv0 = 0
            inv1 = 0
            inv2 = 0
            name = ""
            health = 0
            level = 0
            clear()
            name = input("What is your name?")
            clear()
            print("You wake up on a deserted island \nwith nothing but 1 tool and survival skills.")
            print("Press enter to open your loot.")
            key()
            inv0 = random.randint(1, 3)
            clear()
            if inv0 == 1:
                print("You found a sword!")
                print("STATS:")
                print("Common, 2/10 Rarity")
                print("12 Damage")
                key()
                level = 1
                level1()
            elif inv0 == 2:
                print("You found a dagger!")
                print("STATS:")
                print("Uncommon, 4/10 Rarity")
                print("17 Damage")
                key()
                level = 1
                level1()
            elif inv0 == 3:
                print("You found a baseball bat!")
                print("STATS:")
                print("Common, 3/10 Rarity")
                print("14 Damage")
                key()
                level = 1
                level1()
        if accept == "I accept":
            with open("C:\\Ophidiophobia_REMASTERED\\saves\\main.json", "w") as file:
                file.write("")
                start()
        else:
            mainmenu()
    elif choice == "2":
        load_game()
mainmenu()