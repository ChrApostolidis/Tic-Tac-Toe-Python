class TicTacToe:
    def __init__(self):
        self.board = ["-", "-", "-",
                      "-", "-", "-",
                      "-", "-", "-"]
        self.current_player = 'X'
        self.gameRunning = True

    def welcomeMessage(self):
        print("Welcome to Tic Tac Toe!")
        print("Created with Python by Xristos Apostolidis")
        print("-----------------------")
        print("Enter a number between 1-9 to place your mark:")
        print("1 | 2 | 3")
        print("---------")
        print("4 | 5 | 6")
        print("---------")
        print("7 | 8 | 9")
        print("-----------------------")


    def printBoard(self):
        print(self.board[0] + " | " + self.board[1] + " | " + self.board[2])
        print("----------")
        print(self.board[3] + " | " + self.board[4] + " | " + self.board[5])
        print("----------")
        print(self.board[6] + " | " + self.board[7] + " | " + self.board[8])
        print("-----------------------")

    def resetBoard(self):
        self.board = ["-", "-", "-",
                      "-", "-", "-",
                      "-", "-", "-"]
        self.gameRunning = True

    def move(self):
        # loop till user gives valid input
        # if input bigger than 9 or smaller than 1 or whatever or the spot is already taken, it will ask again 
        # if valid, it put the data in the board and breaks
        while True:
            try:
                move = int(input(f"Player {self.current_player}, enter a move 1-9: ").strip())
                if move < 1 or move > 9:
                    print("Invalid input! Please enter a move between 1 and 9.")
                    self.printBoard()
                    continue
                if self.board[move - 1] == "-":
                    self.board[move - 1] = self.current_player
                    break  # Valid move, exit the loop
                else:
                    print("Spot already taken!")
                    self.printBoard()
            except ValueError:
                    print("Invalid input! Please enter a valid move between 1 and 9.")
                    self.printBoard()

    # Checking all possible winning combinations
    def checkRow(self):
        # Checks rows and returns boolean
        return ((self.board[0] == self.board[1] == self.board[2] != "-") or 
           (self.board[3] == self.board[4] == self.board[5] != "-") or 
           (self.board[6] == self.board[7] == self.board[8] != "-"))
        
    def checkColumn(self):
         # Checks columns and returns boolean
        return ((self.board[0] == self.board[3] == self.board[6] != "-") or 
           (self.board[1] == self.board[4] == self.board[7] != "-") or 
           (self.board[2] == self.board[5] == self.board[8] != "-"))   
        
    def checkDiagonal(self):
         # Checks diagonals and returns boolean
        return ((self.board[0] == self.board[4] == self.board[8] != "-") or 
           (self.board[2] == self.board[4] == self.board[6] != "-"))
        
    # Check for a tie
    def checkTie(self):
        if "-" not in self.board:
            return True
        
    # Switch player
    def switchPlayer(self):
        if self.current_player == "X":
            self.current_player = "O"
        else:
            self.current_player = "X"

    def checkWin(self):
        if self.checkRow() or self.checkColumn() or self.checkDiagonal():
            return True
        return False

    def play(self):
        # This is 3 loops set up works as follows:
        # Outer loop for restarting the game
        # Middle loop for playing a single game
        # Inner loop for asking to play again or exit
        self.welcomeMessage()

        while True:
            self.resetBoard()

            while self.gameRunning:
                self.printBoard()
                self.move()

                if self.checkWin():
                    self.printBoard()
                    print(f"Player {self.current_player} wins!")
                    self.gameRunning = False
                elif self.checkTie():
                    self.printBoard()
                    print("It's a tie!")
                    self.gameRunning = False
                else:
                    self.switchPlayer()

            while True:
                try:
                    playAgain = int(input("Play again press 1? (Exit(0)): "))
                    if (playAgain == 1):
                        self.resetBoard()
                        # Swap who starts next game
                        self.switchPlayer()
                        break # breaking the loop to start a new game
                    elif (playAgain == 0):
                        print("Thanks for playing — goodbye!")
                        return # returing to exit the play function
                    else:
                        print("Invalid input! Please enter 1 to play again or 0 to exit.")
                except ValueError:
                    print("Invalid input! Please enter 1 to play again or 0 to exit.")


game = TicTacToe()
game.play()


