from display import Display,check_win
from control import Control

class Tic_Tac_Toe:
    
    def __init__(self):
        self.display = Display()
        self.player = "X"
        self.running = True
            

    def play(self):

        while self.running:
            self.display.display_func()
            choice = input("choice")
            if choice.lower() == "q":
                break
                
            self.ctrl = Control(choice)
            row,column = self.ctrl.changer()
            if row is not None:
                
                if self.display.board[row][column] == " ":
                    self.display.board[row][column] = self.player
                    winner = check_win(self.display.board)

                    if winner:
                        self.display.display_func()
                        print("You won!")
                        self.running = False
                    else:
                        self.player = "O" if self.player == "X" else "X"
                    
                else:
                    print("Occupied")
            else:
                print("Please input 1-9")
                
            
            
            

def main():
    game = Tic_Tac_Toe()
    game.play()



if __name__ == "__main__":
    main()
