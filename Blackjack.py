from user import Player, Dealer
from deck import Deck
from helper import clear_screen
import sys

p1 = Player()
d1 = Dealer()
deck = Deck()

# Open Application
while True:
    print("Welcome to Blackjack!")
    print("1) Play Game")
    print("2) Quit Game")
    print()

    # Prompt user to enter menu option
    while True:
        try:
            menu_option = int(input("Select 1 or 2: "))
        except ValueError:
            print("Invalid Input")
            continue
        if menu_option == 1 or menu_option == 2:
            break
        else:
            print("Invalid Input")

    match menu_option:
        # Play Game
        case 1:
            while True:
                # Clear and Reset Deck and Hands
                p1.clear_hand()
                d1.clear_hand()
                deck.initialise_deck()

                clear_screen()
                print(f"Balance: ${p1.balance}")

                # Prompt player to place bet
                while True:
                    try:
                        bet = int(input("How much you want to bet?: "))
                    except ValueError:
                        print("Invalid Input")
                        continue
                    if bet > 0 and bet <= p1.balance:
                        break
                    else:
                        print("Invalid Input")

                # Upon successful bet, deal 2 random cards to the player, then to the dealer
                for i in range(2):
                    # Deal to the player
                    p1.add_to_hand(deck.deal_card())
                    # Deal to the dealer after the player has been dealt two cards
                    if i == 1:
                        for j in range(2):
                            d1.add_to_hand(deck.deal_card())

                # Player Natural Blackjack check
                if p1.hand_value() == 21:
                    if d1.hand_value() == 21:
                        d1.show_hand()
                        print("Both Player and Dealer natural blackjack! Push!")
                        break
                    else:
                        d1.show_hand()
                        print("Player Natural Blackjack! You Win!")
                        p1.update_balance(1.5 * bet)
                        break
                
                # Dealer Natural Blackjack Check
                if d1.hand_value() == 21:
                    d1.show_hand()
                    print("Dealer natural blackjack. You Lose.")
                    p1.update_balance(-bet)
                    break

                

                # After cards are dealt, reveal both player and dealer's hands
                print(p1.show_hand())
                print(d1.show_first_hand())

                # Prompt player to hit or stand
                while True:
                    choice = input("Hit or Stand?: ").lower()

                    match choice:
                        case "hit":
                            p1.add_to_hand(deck.deal_card())
                            print(p1.show_hand())
                            if p1.hand_value() > 21:
                                p1.update_balance(-bet)
                                print("Bust! Dealer wins!")
                                break
                        case "stand":
                            print(d1.show_hand())
                            while d1.hand_value() < 17:
                                d1.add_to_hand(deck.deal_card())
                                print(d1.show_hand())
                            if d1.hand_value() > 21:
                                p1.update_balance(bet)
                                print("Dealer Bust! You Win!")
                            else:
                                if d1.hand_value() > p1.hand_value():
                                    p1.update_balance(-bet)
                                    print("Dealer Wins!")
                                elif d1.hand_value() == p1.hand_value():
                                    print("Tie, Push!")
                                else:
                                    p1.update_balance(bet)
                                    print("You Win!")
                            break
                        case _:
                            print("Invalid Input")

                while True:
                    if p1.balance == 0:
                        choice = input("You ran out of money! Play again? (Y/N): ").lower()
                    else:
                        choice = input("Play again? (Y/N: )").lower()

                    match choice:
                        case "y":
                            if p1.balance == 0:
                                p1.reset_balance()
                            break
                        case "n":
                             print("Thank you for playing!")
                             break
                        case _:
                            print("Invalid Input")

                if choice == "n":
                    if p1.balance == 0:
                        p1.reset_balance()
                    break


        # Quit Game
        case 2:
            print("Thanks for playing!")
            sys.exit()
        case _:
            print("Invalid Input")