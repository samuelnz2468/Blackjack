class Player:
    hand = []
    dealer = False

    def __init__(self, name):
        self.name = name

        if name.lower() == "dealer":
            self.dealer = True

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
        

d1 = Player("Dealer")
d1.add_to_hand(1)


## == DEALER ==
# Should show '1' with no trailing comma
# Should show hand value 1
d1.show_hand()
print(d1.hand_value())

d1.add_to_hand(2)

# Should show '1, ##'
# Should show Hand Value 3
d1.show_hand()
print(d1.hand_value())

d1.add_to_hand(3)

# Should show '1, 2, 3'
# Should show hand value 6
d1.show_hand()
print(d1.hand_value())
