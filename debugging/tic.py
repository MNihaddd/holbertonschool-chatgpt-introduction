#!/usr/bin/python3
def print_board(board):
    for row in board:
        print(" | ".join(row))
        print("-" * 5)

def check_winner(board):
    for row in board:
        if row.count(row[0]) == len(row) and row[0] != " ":
            return True

    for col in range(len(board[0])):
        if board[0][col] == board[1][col] == board[2][col] and board[0][col] != " ":
            return True

    if board[0][0] == board[1][1] == board[2][2] and board[0][0] != " ":
        return True

    if board[0][2] == board[1][1] == board[2][0] and board[0][2] != " ":
        return True

    return False

def get_coord(prompt):
    while True:
        value = input(prompt).strip()
        if value in ("0", "1", "2"):
            return int(value)
        print("Invalid input. Enter 0, 1, or 2.")

def tic_tac_toe():
    board = [[" "]*3 for _ in range(3)]
    player = "X"
    while not check_winner(board) and any(" " in row for row in board):
        print_board(board)
        row = get_coord("Enter row (0, 1, or 2) for player " + player + ": ")
        col = get_coord("Enter column (0, 1, or 2) for player " + player + ": ")
        if board[row][col] == " ":
            board[row][col] = player
            if player == "X":
                player = "O"
            else:
                player = "X"
        else:
            print("That spot is already taken! Try again.")

    print_board(board)
    if check_winner(board):
        print("Player " + ("O" if player == "X" else "X") + " wins!")
    else:
        print("It's a draw!")

tic_tac_toe()

