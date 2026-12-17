import random

class Deck:
    def __init__(self):
        self.deck = []
        self.initialise_deck()
    
    # Returns the number of cards in the deck
    def num_cards_in_deck(self):
        return len(self.deck)
    
    # Reveals the cards remaining in the deck
    def reveal_deck(self):

        if not self.deck:
            return "(empty)"
        
        cards = [str(card) for card in self.deck]

        return ", ".join(cards)

    # Resets the deck to 52 cards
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

    # Clears the deck to 0 cards
    def clear_deck(self):
        self.deck.clear()

    # Deal a random card from the deck
    def deal_card(self):
        random_card = self.deck.pop(random.randrange(len(self.deck)))
        
        return random_card
