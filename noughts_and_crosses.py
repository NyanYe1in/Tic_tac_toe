#main
choices = ["X","O"]
def main():
    print("Welcome to TIC TAC TOE")
    print("Choose O or X")
    user_choice = input(" O X")
    print("Choose First or last")
    user_input = input()
    display(0,1)
    user_entry(user_choice,user_input)

def user_entry(user_input):
    ...
def display(row,column):
    board = [
        [" "," "," "],
        [" "," "," "],
        [" "," "," "],
    ]
    board[row][column] = " "
    size = 3
    for i in range(size):
        print(f" {board[i][0]} | {board[i][1]} | {board[i][2]}")
        if i <= 1:
            print(" --+---+--")
        else:
            print("")
#user entry
    ...

#ai

#display


#check win

#check lost


if __name__ == "__main__":
    main()