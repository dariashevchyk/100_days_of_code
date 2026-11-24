import random

ranks = {"2": 2,
         "3": 3,
         "4": 4,
         "5": 5,
         "6": 6,
         "7": 7,
         "8": 8,
         "9": 9,
         "10": 10,
         "J" : 10,
         "Q" : 10,
         "K": 10,
         "A": 11}
list_of_masts = ["♠", "♣", "♥", "♦"]
card_values ={}
for master in list_of_masts:
    for rank, value in ranks.items():
        key = rank + master
        card_values[key] = value

def random_card():
    rndm_card = random.choice(list(card_values))
    return rndm_card

def sum_cards(hand):
    total = 0
    aces = 0
    for card in hand:
        total += card_values[card]
        if card[0] == "A":
            aces += 1
    while total > 21 and aces > 0:
        total -= 10
        aces -= 1
    if len(hand) == 2 and total == 21:
        return 0


    return total
def compare(player_score, dealer_score):
    if player_score == dealer_score:
        return "draw"
    elif dealer_score == 0:
        return "гравець програв"
    elif player_score == 0:
        return "гравець виграв"
    elif player_score > 21:
        return "гравець програв"
    elif dealer_score > 21:
        return "гравець виграв"
    elif player_score > dealer_score:
        return "гравець виграв"
    else:
        return "гравець програв"

