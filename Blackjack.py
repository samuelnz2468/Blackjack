from user import Player, Dealer
from deck import Deck

deck = Deck()

p1 = Player()
d1 = Dealer()

while True:

    bet = p1.place_bet(int(input("How much do you want to bet?")))


    choice = input("Hit or Stand?").lower()

    match choice:
        case "hit":
