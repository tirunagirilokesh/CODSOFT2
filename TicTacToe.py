import math
import random

# Print the board
def print_board(board):
    for i in range(3):
        print(board[i][0], "|", board[i][1], "|", board[i][2])
        if i < 2:
            print("--+---+--")
    print()

# Check for winner
def check_winner(board):
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2]:
            return board[i][0]
        if board[0][i] == board[1][i] == board[2][i]:
            return board[0][i]
    if board[0][0] == board[1][1] == board[2][2]:
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0]:
        return board[0][2]
    return None

# Check if board is full
def is_full(board):
    for row in board:
        for cell in row:
            if isinstance(cell, int):
                return False
    return True

# Minimax algorithm (perfect play)
def minimax(board, depth, is_maximizing):
    winner = check_winner(board)
    if winner == "O":
        return 1
    elif winner == "X":
        return -1
    elif is_full(board):
        return 0

    if is_maximizing:
        best_score = -math.inf
        for i in range(3):
            for j in range(3):
                if isinstance(board[i][j], int):
                    temp = board[i][j]
                    board[i][j] = "O"
                    score = minimax(board, depth + 1, False)
                    board[i][j] = temp
                    best_score = max(best_score, score)
        return best_score
    else:
        best_score = math.inf
        for i in range(3):
            for j in range(3):
                if isinstance(board[i][j], int):
                    temp = board[i][j]
                    board[i][j] = "X"
                    score = minimax(board, depth + 1, True)
                    board[i][j] = temp
                    best_score = min(best_score, score)
        return best_score

# Best move for AI (moderate level)
def best_move(board):
    # 50% chance to play optimally, 50% random
    if random.random() < 0.5:
        # Random move
        available_moves = [(i, j) for i in range(3) for j in range(3) if isinstance(board[i][j], int)]
        return random.choice(available_moves)
    else:
        # Optimal move using minimax
        best_score = -math.inf
        move = None
        for i in range(3):
            for j in range(3):
                if isinstance(board[i][j], int):
                    temp = board[i][j]
                    board[i][j] = "O"
                    score = minimax(board, 0, False)
                    board[i][j] = temp
                    if score > best_score:
                        best_score = score
                        move = (i, j)
        return move

# Main game
def play_game():
    board = [[1, 2, 3],
             [4, 5, 6],
             [7, 8, 9]]
    
    print("Welcome to Tic Tac Toe! (Moderate AI)")
    print_board(board)
    
    # Choose who starts
    first = input("Do you want to start first? (y/n): ").lower()
    human_turn = True if first == "y" else False

    while True:
        if human_turn:
            move = int(input("Enter your move (1-9): "))
            row, col = (move - 1) // 3, (move - 1) % 3
            if isinstance(board[row][col], int):
                board[row][col] = "X"
            else:
                print("Invalid move, try again.")
                continue
        else:
            print("AI is making a move...")
            move = best_move(board)
            board[move[0]][move[1]] = "O"

        print_board(board)
        winner = check_winner(board)

        if winner:
            if winner == "X":
                print("🎉 You win!")
            else:
                print("🤖 AI wins!")
            break
        elif is_full(board):
            print("It's a draw!")
            break

        human_turn = not human_turn

play_game()
