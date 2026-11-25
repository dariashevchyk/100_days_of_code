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
        return "player fails"
    elif player_score == 0:
        return "player wins"
    elif player_score > 21:
        return "player fails"
    elif dealer_score > 21:
        return "player wins"
    elif player_score > dealer_score:
        return "player wins"
    else:
        return "player fails"

def play_game():
    player_hand = []
    dealer_hand = []
    for _ in range(2):
        player_hand.append(random_card())
        dealer_hand.append(random_card())
    game_over = False
    while not game_over:
        player_score = sum_cards(player_hand)
        dealer_score = sum_cards(dealer_hand)
        print(player_hand, player_score, dealer_hand[0])
        if player_score == 0 or dealer_score == 0 or player_score > 21:
            game_over = True
        else:
            y_or_n = input("Do you want get a new card? If yes type 'y', if no - type 'n': ").lower()
            if y_or_n == "y":
                player_hand.append(random_card())
            else:
                game_over = True
    while dealer_score != 0 and dealer_score < 17:
        dealer_hand.append(random_card())
        dealer_score = sum_cards(dealer_hand)
    print(player_hand, player_score)
    print(dealer_hand, dealer_score)
    print(compare(player_score, dealer_score))
game_continue = True
while game_continue:
    play_game()
    y_n = input("Do you want to play again? If yes type 'y', if no - type 'n': ").lower()
    if y_n != "y":
        game_continue = False
    else:
        game_continue = True