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
        if self.dealer:
            if len(self.hand) == 2:
                for index, card in enumerate(self.hand):
                    if index == len(self.hand) - 1:
                        print("##")
                        return self.hand
                    else:
                        print(card, end=", ")

        for index, card in enumerate(self.hand):
            if index == len(self.hand) - 1:
                print(card)
                return self.hand
            else:
                print(card, end=", ")