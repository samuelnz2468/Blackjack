class User:

    def __init__(self):
        self.hand = []

    def add_to_hand(self, card):
        self.hand.append(card)

    def hand_value(self):
        # Count total inital value of the active hand
        total = sum(self.hand)

        # Count the number of aces in the hand
        aces = self.hand.count(11)

        # While the total is above 21, change each ace value to 1 one by one until the total value is 21 or less
        while total > 21 and aces:
            total -= 10
            aces -= 1

        # Return the total hand value of active player
        return total

    def show_hand(self):
        if not self.hand:
            return "(empty)"

        cards = [str(card) for card in self.hand]

        return ", ".join(cards)

class Dealer(User):
    def show_hand(self):
        if not self.hand:
            return "(empty)"

        cards = [str(card) for card in self.hand]

        if len(self.hand) == 2:
            cards[-1] = "##"

        return ", ".join(cards)

class Player(User):
    def __init__(self):
        self.balance = 1000
        super().__init__()
        bet_placed = bet

        self.balance -= bet_placed

        return bet_placed

    # Reset balance to 1000
    def reset_balance(self):
        self.balance = 1000

    # Return balance
    def balance(self):
        return self.balance