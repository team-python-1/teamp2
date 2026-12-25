p1=0
p2=0
gamesp1 = input("p1-inter your game(5games): ")
print("\033[A\033[K\033[A\033[K", end="")
gamesp1 = gamesp1.split("-")  
gamesp1l=["w"+ g for g in gamesp1]
gamesp2 = input("p2-inter your game: ")
print("\033[A\033[K\033[A\033[K", end="")  
gamesp2=gamesp2.split("-")
gamesp2l=["w" + g for g in gamesp2]
def game():
    userp1=input("p1-Guess one of the opposing team's plays:")
    if userp1 in gamesp2l:
        print("yes")
        p1=+1
        print(f"score_p1={p1}")
        print(f"score_p2={p2}")
        gamesp1l.remove(userp1)
    elif userp1 not in gamesp2l:
        print ("false")
        print(f"score_p1={p1}")
        print(f"score_p2={p2}")
        userp2=input("p2-Guess one of the opposing team's plays:")
        if userp2 in gamesp1l:
            print("yes")
            p2= + 1
            gamesp2l.remove(userp2)
            game()
        elif userp2 not in gamesp1l:
            print("false")
            print(f"score_p1={p1}")
            print(f"score_p2={p2}")
            game()
    elif userp1 not in gamesp2l:
        print("false")
        userp2=input("p2-Guess one of the opposing team's plays:")
        if userp2 in gamesp1l:
            print("yes")
            p2= + 1
            gamesp2l.remove(userp2)
    
