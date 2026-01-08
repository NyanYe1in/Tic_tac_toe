class Display():
    board = [
        [" "," "," "],
        [" "," "," "],
        [" "," "," "],
        ]

    def __init__(self,row,column):
        self.row = row
        self.column = column
    
    def display(self):


        for i in range(3):
            print(f" {board[i][0]} | {board[i][1]} | {board[i][2]} ")
            if i <= 1:
                print(" --+---+--")
            else:
                print()
