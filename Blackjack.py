from user import Player, Dealer
from deck import Deck

deck = Deck()

p1 = Player()
d1 = Dealer()

while True:

    print(f"Balance: ${p1.balance()}")

    while True:
        bet = int(input("How much do you want to bet?"))
        if bet <= p1.balance():
            break
        else:
            print("Invalid bet")

    while True:
        choice = input("Hit or Stand?").lower()

        match choice:
            case "hit":
                # Todo
            case "stand":
                # Todo
            case _:
                print("Invalid input")
