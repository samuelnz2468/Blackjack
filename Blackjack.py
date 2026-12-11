from player import Player
from game import Game

game = Game()

p1 = Player("Player")
d1 = Player("Dealer")

print(game.num_cards_in_deck())