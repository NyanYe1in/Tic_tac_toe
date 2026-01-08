from control import Control
class Display():
    

    def __init__(self):

        self.board = [
        [" "," "," "],
        [" "," "," "],
        [" "," "," "],
        ]
    
    def display_func(self):


        for i in range(3):
            print(f" {self.board[i][0]} | {self.board[i][1]} | {self.board[i][2]} ")
            if i <= 1:
                print(" --+---+--")
            else:
                print()
choice = input("choice")
ctrl = Control(choice)
row,column = ctrl.changer()
display = Display()
display.board[row][column] = "X"
display.display_func()