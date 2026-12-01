import random
import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def reset_game(_player_hand, _dealer_hand, _deck):

    # Clear player and dealer's hands
    _player_hand.clear()
    _dealer_hand.clear()

    # Re-initialise the deck
    _deck.clear()
    initialise_deck(_deck)

def initialise_deck(_deck):
    # Assign four Aces in the Deck
    for i in range(4):
        _deck.append(11)

    # Assign four 2-9s in the Deck
    for i in range(8):
        for j in range(4):
            _deck.append(i + 2)

    # Assign four 10-Kings in the Deck
    for i in range(4):
        for j in range(4):
            _deck.append(10)

def deal_card(_active_hand, _deck):
    # Random chosen card from the deck
    random_card = _deck.pop(random.randint(0, len(_deck) - 1))

    # Add to the active hand the card that was randomly chosen from the deck
    _active_hand.append(random_card)

def hand_value(hand):
    # Count total inital value of the active hand
    total = sum(hand)

    # Count the number of aces in the hand
    aces = hand.count(11)

    # While the total is above 21, change each ace value to 1 one by one until the total value is 21 or less
    while total > 21 and aces:
        total -= 10
        aces -= 1

    # Return the total hand value of active player
    return total

def show_hand(_active_hand, _DEALER_FIRST=False):
    # Print "Hand is Empty" if there are no cards in active player's hand
    if not _active_hand:
        print("Hand is Empty!")
    else:
        print("Hand: ", end="")
        for i in range(len(_active_hand)):
            # If iterated card is not the last card in the hand, add trailing comma
            if i != (len(_active_hand) - 1):
                print(_active_hand[i], end=", ")    
            # Otherwise just print the card
            else:
                # If this is the dealer's first hand, hide the second card
                if _DEALER_FIRST and (len(_active_hand) == 2):
                    print("##")
                else:
                    print(_active_hand[i])    

def bust(_active_hand):
    return hand_value(_active_hand) > 21

def play_turn(_player_hand, _dealer_hand, _deck, _balance, _bet):
    print()

    # Deal player starting hand and reveal them
    print("Player's ", end="")
    for i in range(2):
        deal_card(_player_hand, _deck)
    show_hand(_player_hand)

    # Deal dealer's starting hand and reveal first but hide second card
    print("Dealer's ", end="")
    for i in range(2):
        deal_card(_dealer_hand, _deck)
    show_hand(_dealer_hand, True)

    print()

    # Peek check - Run if dealer has natural blackjack
    if hand_value(_dealer_hand) == 21:
        # Reveal the dealer's hand
        print("Dealer's ", end="")
        show_hand(_dealer_hand)
        # "Push" if both player and the dealer have natural blackjack
        if hand_value(_player_hand) == 21:
            return "push"
        # Otherwise the dealer automatically wins
        else:
            return "lose"

    # Player natural blackjack (dealer blackjack already handled above)
    if hand_value(_player_hand) == 21:
        # Reveal the dealer's hidden card before ending the round
        print("Dealer's ", end="")
        show_hand(_dealer_hand)
        return "blackjack"

    print("== Player's Turn ==")
    while True:
        choice = input("Hit/Stand/Double Down?: ").lower()
        if choice == "hit":
            deal_card(_player_hand, _deck)
            print()
            print("Player's ", end="")
            show_hand(_player_hand)
            if bust(_player_hand):
                # Reveal the dealer's hidden card before ending the round
                print("Dealer's ", end="")
                show_hand(_dealer_hand)
                return "lose"
            # Auto stand if player hand value is 21
            if hand_value(_player_hand) == 21:
                break
        elif choice == "stand":
            break
        elif choice == "double down":
            if len(_player_hand) != 2:
                print("You can only double down on your starting hand")
                continue            
            if _bet * 2 > _balance:
                print("You cannot double down more than your balance")
                continue
            deal_card(_player_hand, _deck)
            print()
            print("Player's ", end="")
            show_hand(_player_hand)
            if bust(_player_hand):
                # Reveal the dealer's hidden card before ending the round
                print("Dealer's ", end="")
                show_hand(_dealer_hand)
                return "lose dd"
            break
        else:
            print("Invalid Input")

    print()

    # Then Dealer's Turn
    print("== Dealer's Turn ==")
    print("Dealer's ", end="")
    show_hand(_dealer_hand)
    while hand_value(_dealer_hand) < 17:
        deal_card(_dealer_hand, _deck)
        print("Dealer's ", end="")
        show_hand(_dealer_hand)
    if bust(_dealer_hand):
        if choice == "double down":
            return "win dd"
        return "win"

    # Compare Player and Dealer's hand
    if hand_value(_player_hand) > hand_value(_dealer_hand):
        if choice == "double down":
            return "win dd"
        return "win"
    elif hand_value(_player_hand) < hand_value(_dealer_hand):
        if choice == "double down":
            return "lose dd"
        return "lose"
    else:
        return "push"

def full_game():

    player_hand = []
    dealer_hand = []
    deck = []
    balance = 1000

    reset_game(player_hand, dealer_hand, deck)
    
    print("Welcome to Blackjack!")
    print("1. Play")
    print("2. Quit Game")

    while True:
        choice = input("Choice (1/2): ")

        match choice:
            # Play
            case "1":
                while True:
                    # Input Bet
                    while True:
                        clear_screen()
                        print(f"Balance: ${balance}")
                        bet = input("How much do you want to bet?: ")
                        if bet.isdigit() and 0 < int(bet) <= balance:
                            bet = int(bet)
                            break
                        else:
                            print("Invalid input")

                    # Play Game
                    outcome = play_turn(player_hand, dealer_hand, deck, balance, bet)

                    print()

                    match outcome:
                        case "blackjack":
                            print("Blackjack! You Win!")
                            balance += bet * 3 // 2
                        case "win":
                            print("You Win!", end=" ")
                            balance += bet
                        case "lose":
                            print("You Lose.", end=" ")
                            balance -= bet
                        case "push":
                            print("Push!", end=" ")
                        case "win dd":
                            print("You Win!", end=" ")
                            balance += 2 * bet
                        case "lose dd":
                            print("You Lose.", end=" ")
                            balance -= 2 * bet

                    if balance <= 0:
                        print("You ran out of money! Game over.")
                        return

                    print(f"New Balance: ${balance}")

                    print()

                    while True:
                        choice = input("Play again? (Y/N): ").lower()
                        if choice == "y":
                            reset_game(player_hand, dealer_hand, deck)
                            break
                        elif choice == "n":
                            clear_screen()
                            print(f"You leave with ${balance}. Thanks for playing!")
                            return
                        else:
                            print("Invalid Input")
            # Quit
            case "2":
                print("Goodbye!")
                return
            case _:
                print("Invalid Input")

full_game()



