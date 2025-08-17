import os
print("welcome to the secret auction programme. ")
dit={}
should_continue=True
while should_continue:
    name=input("ente your name. ")
    bid=int(input("enter bid amount. $"))
    dit[name]=bid
    again=input("are there any bidders 'yes' or 'no'.")
    if again=="no":
        should_continue=False
    os.system('cls')
for key in dit:
    max=dit[key]
    winner=key
    if max>dit[key]:
        max=dit[key]
        winner=key
print(f"The winner is {winner} with a bid of ${bid}.")