import time
import sys

hasKeys = False
hasMap = False
hasRing = False
continueGame = False

print("You wake up in a bedroom")
userInput = input("Look around (a) or return to slumber (b) \n")
while True:
    if userInput == "a":
        print("You see keys, a map, and a decoding ring")
        continueGame = True
        break
    elif userInput =="b":
        print("You attempt return to slumber.")
        print("In the corner of your eye, you saw something staring at you...")
        time.sleep(1)
        print("ģ̴͎͎͕͍̮̞̞̘̺͎͎͈̒̊͛̆̎͛͑̄̋́͝ǫ̵̛̞̝̦͎̭̻̰̀́̋̆́̕͜o̵̜̔̽̅̕̚͜ḑ̸͓̱̠̭̣̣̃͑̔̌̉̕͝ ̶̧̢̨̛̗̪̯̝͚̬̫̼̯͕͓͒̑̋͋́͊ǹ̶̲͍̊̒̽͛̚͝͝i̵̧̡̬̰̙͎̫̻̊͊̉̊͑͐͝g̶̢̖͍̝̰̘̺̫̼͖̮̠̊͂͋͐̈̆̀͗̆͊͒̀͠͝h̷̢̖̭̯̣͆̔̅̽̊̓̐͒́̽̓t̷͊̋͜͝.̷͚͉͙̜͗")
        sys.exit()
    else:
        userInput = input("Retry, do you look around (a) or return to slumber (b) \n")

if continueGame == True:
    print("You can only grab two items")
    print("You can grab... \n(a) The keys and map  \n(b) The keys and decoding ring  \n(c) The map and decoding ring ")
    grabbedItems = input("Which items do you want to grab? \n")
    
    while True: 
        if not (grabbedItems == "a" or grabbedItems == "b" or grabbedItems == "c"):
            grabbedItems = input("Retry, which items do you want to grab? a, b, or c \n")
        else: 
            break

    match grabbedItems:
        case "a":
            hasKeys = True
            hasMap = True
            time.sleep(1)   
            print("You grab the Keys and a Map")
        case "b":
            hasKeys = True
            hasRing = True
            time.sleep(1)   
            print("You grab the Keys and a Ring")
        case "c":
            hasMap = True
            hasRing = True
            time.sleep(1)   
            print("You grab the Ring and a Map")
    
    time.sleep(1)
    print("You look around and see a door")
    time.sleep(1)
    print("You walk towards the door")
    if hasKeys:
        time.sleep(1)
        print("You use your keys and open the door to reveal a room with three different doors")
    else:
        time.sleep(1)
        doorInput = input("You realize the door is locked, how do you want to open the door? \n(a) Break it down \n(b) Use the paperclip in your pocket and pick the lock\n(c) Suffer silently")

        while True: 
            if not (doorInput == "a" or doorInput == "b" or doorInput == "c"):
                doorInput = input("Retry, \n(a) Break it down \n(b) Use the paperclip in your pocket and pick the lock\n(c)Suffer silently\n")
            else: 
                break
        retry = True
        while retry: 
            match doorInput:
                case "a":
                    time.sleep(1)
                    print("You break down the door")
                    time.sleep(1)
                    print("You see something staring at you")
                    time.sleep(1)
                    print("...")
                    time.sleep(2)
                    print("ģ̴͎͎͕͍̮̞̞̘̺͎͎͈̒̊͛̆̎͛͑̄̋́͝ǫ̵̛̞̝̦͎̭̻̰̀́̋̆́̕͜o̵̜̔̽̅̕̚͜ḑ̸͓̱̠̭̣̣̃͑̔̌̉̕͝ ̶̧̢̨̛̗̪̯̝͚̬̫̼̯͕͓͒̑̋͋́͊ǹ̶̲͍̊̒̽͛̚͝͝i̵̧̡̬̰̙͎̫̻̊͊̉̊͑͐͝g̶̢̖͍̝̰̘̺̫̼͖̮̠̊͂͋͐̈̆̀͗̆͊͒̀͠͝h̷̢̖̭̯̣͆̔̅̽̊̓̐͒́̽̓t̷͊̋͜͝.̷͚͉͙̜͗")
                    sys.exit()
                    break
                case "b":
                    time.sleep(1)
                    print("You reach for the paperclip in your pocket")
                    time.sleep(1)
                    print("Grabbing it out and you bend the paperclip just right")
                    time.sleep(1)
                    print("You insert it into the keyhole and attempt to pick the lock")
                    time.sleep(1)
                    print("You successfully open the door to reveal 3 different doors")
                    retry = False
                case "c":
                    time.sleep(5)
                    print("You suffered silently")
                    time.sleep(2)
                    doorInput = input("How do you want to open the door? \n(a) Break it down \n(b) Use the paperclip in your pocket and pick the lock\n(c) Suffer silently\n")
    
    if hasMap:
        time.sleep(2)
        print("You remember the map you grabbed from the room")
        time.sleep(1)
        print("You look at the map and see that the first door isn't safe, the second one needs a decoding ring, and the last one needs a key") 
    else:
        time.sleep(1)
        print("You think about the map you could've grabbed earlier")
        time.sleep(1)
        print("You look around and see three doors that look the exact same")
    
    time.sleep(1)
    retry = True

    while retry:
        door_choice = input("Which door do you attempt to enter \n(a) The first door \n(b) The second door \n(c) The third door")
        while True: 
                if not (door_choice == "a" or door_choice == "b" or door_choice == "c"):
                    door_choice = input("Retry, \n(a) The first door \n(b) The second door \n(c) The third door\n")
                else: 
                    break
            
        match door_choice:
            case "a":
                time.sleep(1)
                print("The door creaks open")
                time.sleep(2)
                print("You open the door to reveal a bottomless pit")
                time.sleep(1)
                print("For some reason, you think to jump in")
                time.sleep(1)
                print("You are now endlessly falling...")
                sys.exit()
            case "b":
                time.sleep(1)
                print("You stare at a code, you ruffle through your stuff for the decoding ring")
                if hasRing:
                    time.sleep(1)
                    print("Luckily you found the decoding ring")
                    time.sleep(1)
                    print("The code on the door is SBYXGNYR")
                    time.sleep(1)
                    print("You turn the ring 13 times, and see that S = F")
                    time.sleep(1)
                    print("You decode it to find that SBYXGNYR is FOLKTALE, and you enter that code into the combination lock")
                    time.sleep(1)
                    print("You made it out!")
                    sys.exit()
                else: 
                    time.sleep(1)
                    print("You realize you don't have the ring and can't go through this door")
            case "c":
                time.sleep(1)
                print("You stare at the lock, and ruffle through your stuff for your keys")
                if hasKeys:
                    time.sleep(1)
                    print("Luckily you found the keys")
                    time.sleep(1)
                    print("You put the key into the lock and twist")
                    time.sleep(1)
                    print("You made it out!")
                    sys.exit()
                else: 
                    time.sleep(1)
                    print("You realize you don't have the ring and can't go through this door")

                