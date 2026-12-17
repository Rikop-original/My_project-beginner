import random
computer = random.choice(["s", "w", "g"])
youstr=input("Enter your choice : ")
m=youstr.lower()
youdict={"snake":"s","water":"w","gun":"g"}
rev={"s":"snake","w":"water","g":"gun"}
n=rev[computer]
you = youdict[m]
print("yourchoice : ",m)
print("computer choice : ",n)
if(you == computer):
    print ("it's a draw !")

else:
    if(computer == "s" and you == "w"):
        print("You lost ! Try again")    
    elif(computer == "w" and you == "g"):
        print("You lost ! Try again") 
    elif(computer == "g" and you == "w"):
        print("You won ! Try again") 
    elif(computer == "s" and you == "g"):
        print("You won ! Try again") 
    elif(computer == "w" and you == "s"):
        print("You won ! Try again") 
    elif(computer == "g" and you == "s"):
        print("You lost ! Try again") 
    else:
        print("something went wrong error")               


