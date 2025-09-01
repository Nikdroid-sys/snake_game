import random

def create_board(size):
    return [[(i + j * size + 1) for i in range(size)] for j in range(size)]

def roll_dice():
    return random.randint(1, 6)

def play_game(board_size):
    board = create_board(board_size)
    total_cells = board_size * board_size
    
    player_positions = [0, 0, 0, 0]
    player_history = [[], [], [], []]
    roll_history = [[], [], [], []]
    win_status = [0, 0, 0, 0]
    game_over = False
    current_player = 0
    
    print(f"Grid Size: {board_size}x{board_size}")
    print("Player Column | Dice Roll History | Position History | Win Status")
    
    while not game_over:
        dice_roll = roll_dice()
        
        if player_positions[current_player] + dice_roll <= total_cells:
            player_positions[current_player] += dice_roll
        
 
        roll_history[current_player].append(dice_roll)
        player_history[current_player].append(player_positions[current_player])
        

        if player_positions[current_player] == total_cells:
            win_status[current_player] = 1
            game_over = True
            print(f"Player {current_player + 1} | {', '.join(map(str, roll_history[current_player]))} | {', '.join(map(str, player_history[current_player]))} | {win_status[current_player]}")
            break
        

        current_player = (current_player + 1) % 4
    

    for i in range(4):
        print(f"Player {i + 1} | {', '.join(map(str, roll_history[i]))} | {', '.join(map(str, player_history[i]))} | {win_status[i]}")
    

    winner = win_status.index(1) + 1  
    print(f"\nPlayer {winner} wins the game!")

def main():
    size = int(input("Enter the board size: "))
    play_game(size)

if __name__ == "__main__":
    main()
