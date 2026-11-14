import os
print("Welcome to the secret auction program.\n")
bid_dict = {}
next_bid = True

while next_bid is True:
    name = input("What is your name? \n")
    bid = None
    while bid is None:
        try:
            bid = float(input("What is your bid? \n"))
            if bid<0:
                print("Sorry, your bid cannot be negative.")
                bid = None
        except ValueError:
            print("Sorry, only numbers are allowed.\n")

    other_bidders = input("Are there any other bidders? Type 'yes' or 'no'.\n").lower()
    while other_bidders not in ('no', 'yes'):
        print("Write only 'yes' or 'no'")
        other_bidders = input("Are there any other bidders? Type 'yes' or 'no'.\n").lower()
    bid_dict[name] = bid
    if other_bidders == "no":
        next_bid = False
    elif other_bidders == "yes":
        os.system("cls")

win_bid = 0
win_name = ""
for name in bid_dict:
    if bid_dict[name] > win_bid:
        win_name = name
        win_bid = bid_dict[name]
print(f"The winner is: {win_name}, the biggest bid is {win_bid} ")
