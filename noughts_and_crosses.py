#main
def main():
    user_input = input()
    display()
    user_entry(user_input)

def display():
    board = [
        ["1","2","3"],
        ["4","5","6"],
        ["7","8","9"],
    ]
    size = 3
    for i in range(size):
        print(f" {board[i][0]} | {board[i][1]} | {board[i][2]}")
        print(i)
        if i <= 1:
            print(" --+---+--")
        else:
            print("")
#user entry
def user_entry(user_input):
    ...

#ai

#display


#check win

#check lost


if __name__ == "__main__":
    main()