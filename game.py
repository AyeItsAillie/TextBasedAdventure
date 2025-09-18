import time
hasPhone = False
route = "none"
phoneMelted = False
ending = "none"


playerName = input("Enter your name: ")
playerName
print("Hello " + playerName + ". You are about to have an amazing adventure!" )
input("Press enter to continue.")

print("*BANG* You hear a loud noise and jolt awake, and see something fly by your window. You check your phone and see that its 2:31am.")


#3b 
def my_temp_function(fname):
  print(fname + " was your player name.")

#3c
def run_summery(fname, froute):
  print(fname + " was your player name. " + froute + " was your route.")




def choice_one():
    global hasPhone
    global route
    global phoneMelted

    choice = input("What do you want to do?").lower()
    if choice == "grab phone":
        if hasPhone == False:
            print("You grabbed your phone!")
            hasPhone = True
            choice_one()
        else:
            print("You already have your phone!")
            choice_one()
    elif choice == "go outside": 
        print("You head downstairs and go outside.")
        pass
    elif choice != "grab phone" :
        print ("Invalid input.")
        print ("Your options are 'go outside' or 'grab phone'.")
        choice_one()
 
#3a
def choice_two():
    global hasPhone
    global route
    global phoneMelted

    print("You take a look in front of your house, and you see a meteor crashed onto the ground!")
    choice = input("What do you want to do?").lower()
    if choice == "phone":
        if hasPhone == False:
            print("You never grabbed your phone!")
            choice_two()
        elif hasPhone == True:

            #print("You grab your phone and call your friend Kelsey for help. She comes over and sends the meteor back to space. You Win!")
            #2e
            hairStyle = ["Bald", "Brown haired", "Purple haired"]
            friendNames = ["Jules", "Helen", "Poppy"]
            print ("You look at your phone and call:")
            for x in hairStyle:
             for y in friendNames:
                
                print(x, y)
                print ("They all come over and send the metor back to space. You win!")

    elif choice == "touch": 
        print("You touch the meteor and your body combusts into flames. But strangely, it doesn’t hurt… You flex your arm and fire shoots out of your hand! You must have super powers now??")
        route = "superpower"
    elif choice != "phone" or "touch" :
        print ("Invalid input.")
        print ("Your options are 'phone' or 'touch'.")
        #4b
        choice_two()

def super_route_one():
    global hasPhone
    global route
    global phoneMelted
    
    choice = input("What do you want to do?").lower()
    if choice == "phone":
        if hasPhone == True:
            hasPhone = False
            phoneMelted = True
            print("You reach into your pocket to grab your phone, but it melts in your hands.")
            super_route_one()
        elif hasPhone == False:
            if phoneMelted == True:
                print("You melted your phone earlier.")
                super_route_one()
            elif phoneMelted == False:
                print("You never grabbed your phone!")
                super_route_one()
    elif choice == "rob bank":
        route = "supervillan"
    elif choice == "find help":
        print("Unsure where to go in this situation, you run to the police station for help. " \
        "You walk through the open door and explain your situation")
        print("'Ah.. Nathan come over here' The man you were talking to says")
        print("You see who you presume to be Nathan walk over to you.")
        
        route = "superhero"
    elif choice != "rob bank" or "find help" or "phone" :
        print ("Invalid input.")
        print ("Your options are 'phone' or 'rob bank' or 'find help'.")
        super_route_one()
        


def villan_route_one():
    global hasPhone
    global route
    global phoneMelted

    print("You head over to the nearest bank. You decide to just walk because you think it might be too dangerous to drive, " \
    "luckily you live within walking distance so within 5 minutes you arrive.")

    

def hero_route_one():
    global hasPhone
    global route
    global phoneMelted
    global ending

    print("'Follow me.' He says and motions for you to follow.")
    choice = input("What do you do?").lower()
    if choice == "follow":
        print("You decide to follow Nathan")
        pass
    elif choice == "leave":
        print("You turn around to leave, changing your mind, but as you walk out the door you hear someone yell 'Threat is leaving the building, Subdue them.' Thats the last thing you hear as you feel a sharp pain in your neck and your vision goes black.")
        ending == "subdued"
    elif choice == "look around":
        print("You take a look around and notice that theres a few officers standing at the sides of the room with their hands on their holsters looking at you"".")
        hero_route_one()
    elif choice != "follow" or "leave" or "look around" :
        print("Invalid Input")
        print("Your options are 'look around', 'follow' or 'leave'")
        hero_route_one()
     

def hero_route_two():
    print("")





#start of game


choice_one()

choice_two()

if route == "superpower":
    super_route_one()

if route == "supervillan":
    villan_route_one()

if route == "superhero":
    hero_route_one()
    if ending == "subdued":
        print("You have been subduded. Game over.")
        quit
    hero_route_two()




if playerName == "debug":
    global testVar
    testVar = "empty"
    #2a
    #for testing
    endVariables = [playerName, hasPhone, phoneMelted, route, testVar]
    for x in endVariables:
      print(x)
      if x == phoneMelted:
      #2d
        continue
      print("message test")
      if x == route:
      #2c
       break

if playerName == "debug":
    #2b i really dont know how to fit this into my game currently :( 
    number = 1
    while number < 6:
      print(number)
    number += 1

 
my_temp_function(playerName)
run_summery(playerName, route)



