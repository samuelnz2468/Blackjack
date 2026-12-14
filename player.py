class Player:

    def __init__(self, name):
        self.name = name
        self.hand = []
        self.dealer = name.lower() == "dealer"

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

        # Hide the dealer's second card while they hold their starting hand
        if self.dealer and len(self.hand) == 2:
            cards[-1] = "##"

        return ", ".join(cards)