from player import Player
from game import Game

game = Game()

p1 = Player("Player")
d1 = Player("Dealer")

# Print number of cards in the game's deck
print(f"Original number of cards in the deck: {game.num_cards_in_deck()}")

# Print number of cards in the player's hand
print(f"Cards in the player's inital hand: {p1.show_hand()}")

# Add a random card from the deck to player's hand
random_card = game.deal_card()
print(f"adding {random_card} to Player's hand")
p1.add_to_hand(random_card)

# Print number of cards in the game's deck
print(f"Updated number of cards in the deck: {game.num_cards_in_deck()}")

# Print number of cards in the player's hand
print(f"Updated cards in the player's hand: {p1.show_hand()}")