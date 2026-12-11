class Game:
    def __init__(self):
        self.deck = []
        self.initialise_deck()
    
    def num_cards_in_deck(self):
        return len(self.deck)
    
    def initialise_deck(self):
        # Clear deck content first
        self.clear_deck()

        # Add four 2-9's in the deck
        for i in range(9):
            # Skip 1
            if i == 0:
                continue
            # Add four 2-9's
            for j in range(4):
                self.deck.append(i + 1)
        
        # Add four 10-King's in the deck
        for i in range(4):
            for j in range(4):
                self.deck.append(10)

        # Add four Aces in the deck
        for i in range(4):
            self.deck.append(11)

    def clear_deck(self):
        self.deck.clear()