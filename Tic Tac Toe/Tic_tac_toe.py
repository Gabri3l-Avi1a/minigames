import os

class TicTacToe(object):
    def __init__(self, player1, player2):
        self.player1_name = player1
        self.player2_name = player2
        self.start_ttt()
        # CARRYING OVER PLAYER NAMES, GAME LOG LOCATIONS AND SHIT LIKE THAT

    def print_board(self, board):
        print(" " + board[0] + " | " + board[1] + " | " + board[2])
        print("-----------")
        print(" " + board[3] + " | " + board[4] + " | " + board[5])
        print("-----------")
        print(" " + board[6] + " | " + board[7] + " | " + board[8])

    def check_winner(self, board, player):
        win_conditions = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
            [0, 3, 6], [1, 4, 7], [2, 5, 8],  # columns
            [0, 4, 8], [2, 4, 6]              # diagonals
        ]
        for condition in win_conditions:
            if all(board[pos] == player for pos in condition):
                return True
        return False

    def save_game_log(self, log, filename):
        directory = log_location
        if not os.path.exists(directory):
            os.makedirs(directory)
        file_path = os.path.join(directory, filename)
        with open(file_path, "w") as file:
            for line in log:
                file.write(line + "\n")

    def start_ttt(self):
        print("Welcome to Tic-Tac-Toe!")
        current_player = "X"
        players = {"X": self.player1_name, "O": self.player2_name}

        board = [" "]*9
        game_log = []

        self.print_board(list(map(str, range(1, 10))))
        print(players[current_player] + " goes first.")

        while True:
            try:
                move = int(input(players[current_player] + ", enter your move (1-9): ")) - 1
                
                
                if move<10:
                    if board[move] != " ":
                        print("That position is already taken. Try again.")
                        continue
                    board[move] = current_player

                # Append move and current board state to game log
                game_log.append("Move by " + players[current_player] + ": " + str(move + 1))
                game_log.append("Board state:")
                game_log.append(" " + board[0] + " | " + board[1] + " | " + board[2])
                game_log.append("-----------")
                game_log.append(" " + board[3] + " | " + board[4] + " | " + board[5])
                game_log.append("-----------")
                game_log.append(" " + board[6] + " | " + board[7] + " | " + board[8])

                # Print updated board state
                self.print_board(board)

                if self.check_winner(board, current_player):
                    game_log.append(players[current_player] + " wins!")
                    self.save_game_log(game_log, "game_log.txt")
                    print(players[current_player] + " wins!")
                    break
                elif " " not in board:
                    game_log.append("It's a draw!")
                    self.save_game_log(game_log, "Tic_Tac_Toe_log.txt")
                    print("It's a draw!")
                    break
                else:
                    current_player = "O" if current_player == "X" else "X"
            except ValueError:
                print("Invalid input. Please enter a number between 1 and 9.")

if __name__ == "__main__":
    
    PLACEHOLDER = r'C:\Users\gabri\GAME LOGS PYTHON'
    log_location = (PLACEHOLDER) #enter log location
    player1=input('Enter Player 1s Name:')
    player2=input('Enter Player 2s Name:')
    SCREEN_WIDTH=600
    SCREEN_HEIGHT=600
    TicTacToe(player1, player2)
