def show_board(board):
    """Print the board, keeping each cell's list index visible to players."""
    print()
    print(f" {board[0]} | {board[1]} | {board[2]}")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]}")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]}")
    print()


def has_won(board, player):
    """Return True when the player occupies any complete row, column, or diagonal."""
    winning_lines = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6),
    ]

    for line in winning_lines:
        if board[line[0]] == player and board[line[1]] == player and board[line[2]] == player:
            return True

    return False


def play_game():
    """Run one round, alternating turns until someone wins or the board is full."""
    # Numbered cells make the available positions clear before they are played.
    board = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]
    player = "X"

    while True:
        show_board(board)
        choice = input(f"Player {player}, choose a number (1-9): ")

        # Reject malformed and out-of-range input before using it as a board index.
        if not choice.isdigit() or int(choice) < 1 or int(choice) > 9:
            print("Please enter a number from 1 to 9.")
            continue

        # Convert the player's 1-9 choice to the board's zero-based list index.
        position = int(choice) - 1
        if board[position] == "X" or board[position] == "O":
            print("That spot is already taken. Try again.")
            continue

        board[position] = player

        # Check for a win before checking for a draw, since the final move can do either.
        if has_won(board, player):
            show_board(board)
            print(f"Player {player} wins!")
            break

        if all(space == "X" or space == "O" for space in board):
            show_board(board)
            print("It's a draw!")
            break

        # Only switch players after a valid move that did not end the round.
        if player == "X":
            player = "O"
        else:
            player = "X"


def main():
    """Start rounds and offer a replay after each completed game."""
    print("Welcome to Tic-Tac-Toe!")

    while True:
        play_game()
        again = input("Play again? (y/n): ").lower()
        if again != "y":
            print("Thanks for playing!")
            break


main()
