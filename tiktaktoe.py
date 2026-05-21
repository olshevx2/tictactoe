def check_winner(board, player):
    winning_combinations = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]
    for combo in winning_combinations:
        if board[combo[0]] == player and board[combo[1]] == player and board[combo[2]] == player:
            return True
    return False

def check_draw(board):
    return all(cell != " " for cell in board)

def print_board(board):
    print(f" {board[0]} │ {board[1]} │ {board[2]}")
    print("───┼───┼───")
    print(f" {board[3]} │ {board[4]} │ {board[5]}")
    print("───┼───┼───")
    print(f" {board[6]} │ {board[7]} │ {board[8]}")

board = [" "]*9
current_player = "X"

while True:
    print_board(board)
    print(f"Ход игрока {current_player}")
    
    try:
        number = int(input("Твой ход (1-9): "))
    except ValueError:
        print("Введи число от 1 до 9!")
        continue
    
    if number < 1 or number > 9:
        print("Число должно быть от 1 до 9!")
        continue
    
    index = number - 1
    
    if board[index] != " ":
        print("Клетка занята! Ходи заново.")
        continue
    
    board[index] = current_player
    
    if check_winner(board, current_player):
        print_board(board)
        print(f"Игрок {current_player} победил!")
        break
    
    if check_draw(board):
        print_board(board)
        print("Ничья!")
        break
    
    current_player = "O" if current_player == "X" else "X"