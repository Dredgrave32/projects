# day 8. make a list of 5 games you like, loop through it and print each one with its number in front like `1. Tetris`.

# Build the list of games in a varible
games = ('Castlevania', 'God of War', 'Legend of Zelda', 'Devil May Cry', 'Choas Legions')
# Step 2 make a game counter to output a game number
game_count = 0

for g in range(len(games)):             # Step 3 is to make a for loop to interate the list
    game_count += 1                     # Step 4 increase the step counter to the number of the list
    print(f'{game_count}. {games[g]}')  # Step 5 Print a f-string to output the right format of '#. Game'