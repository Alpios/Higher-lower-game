import art
import random
import game_data
def compare(ans,cho1,cho2):
    """Compares the follower count of the two choices and the given answer then returns a output either True or False"""
    ch1=cho1["follower_count"]
    ch2=cho2["follower_count"]

    if ans =="A":
        if ch1 > ch2:
            return True
        else:
           return False

    elif ans =="B":
        if ch2 > ch1:
            return True
        else:
            return False




def main():
    total_score=0
    print(art.logo)
    
    choice1=random.choice(game_data.data)

    game_over=False
    while not game_over:
        
        choice2 = random.choice(game_data.data)
        if choice1==choice2:
            choice2=random.choice(game_data.data)
        print("Compare A:",choice1["name"],",",choice1["description"],",",choice1["country"])
        print(art.vs)
        print("Against B:",choice2["name"],",",choice2["description"],",",choice2["country"])
        answer=input("Who has more followers? Type 'A' or 'B': ")
        answer=answer.upper()
        result=compare(answer,choice1,choice2)
        if result:
            total_score+=1
            print("\n"*10)
            print(art.logo)
            print(f"You're right!Current score {total_score}")
            choice1=choice2
        else:
            print("\n"*20)
            print(art.logo)
            print(f"Sorry, that's wrong.Final score {total_score}")
            game_over=True
game_start=input("Do you want to play the game type 'yes' or 'no': ")
if game_start == "yes":
    main()
else:
    print("Bye Bye")