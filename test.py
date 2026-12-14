from user import Player, Dealer
from game import Game

# == DECK TESTING ==
# 1. Create deck
g1 = Game()
print(g1)

# 2. Initialise Deck
g1.initialise_deck()

# 3. Reveal number of cards in the deck
print(g1.num_cards_in_deck())

# 4. Reveal all cards in the deck
print(g1.reveal_deck())

# 5. Deal random card in the deck
print(g1.deal_card())

# 6. Reveal remaining number of cards in the deck again
print(g1.num_cards_in_deck())

# 7. Reveal all remaining cards in the deck
print(g1.reveal_deck())

# 8. Clear the deck
g1.clear_deck()

# 9. Reveal all remaining cards in the deck
print(g1.reveal_deck())

# 10. Initialise Deck
g1.initialise_deck()

# 11. Reveal number of cards in the deck
print(g1.num_cards_in_deck())

# 12. Reveal all cards in the deck
print(g1.reveal_deck())


# == PLAYER TESTING ==
# 1. Create Player

# 2. Add 1 Card to the Deck