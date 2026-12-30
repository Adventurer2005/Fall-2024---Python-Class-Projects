import random

def display_board(board):
    for i in range(len(board)):
        ln = board[i]
        print(("+" + "-"*7)*3+"+",
        ("|"+" "*7)*3+"|", sep="\n", end="\n")
        for j in range(len(ln)):
            print("|"+" "*3+f"{board[i][j]}"+" "*3, end="")
        print("|", ("|"+" "*7)*3+"|", sep="\n")
    print(("+" + "-"*7)*3+"+")

def enter_move(board):
    entry = int(input("Enter your move: "))
    fields = make_list_of_free_fields(board)
    if entry in fields:
        board[(entry-1)//3][(entry-1)%3] = "O"
    else:
        print(f"Square {entry} has already been taken.")
        enter_move(board)
    return board

def make_list_of_free_fields(board):
    free_fields = []
    for i in range(len(board)):
        for j in board[i]:
            if j != "X" and j != "O":
                free_fields.append(j)
            else:
                pass
    return free_fields

def victory_for(board, sign):
    column = [True]*3
    diag = [True]*2
    for i in range(len(board)):   
        if board[i] == [sign]*3:
            return True
        for j in range(len(board[i])):
            if board[i][j] != sign:
                column[j] = False
        if board[i][i] != sign:
            diag[0] = False
        if board[i][-i-1] != sign:
            diag[1] = False
    if True in column:
        return True
    if True in diag:
        return True
    else:
        return False

def draw_move(board):
    com = random.randint(1,9)
    fields = make_list_of_free_fields(board)
    if com in fields:
        board[(com-1)//3][(com-1)%3] = "X"
    else:
        draw_move(board)
    return board

def main():
    board = [[1,2,3],
            [4,"X",6],
            [7,8,9]]
    victory = False
    defeat = False

    while not victory and not defeat:
        display_board(board)
        board = enter_move(board)
        victory = victory_for(board, "O")
        display_board(board)
        board = draw_move(board)
        defeat = victory_for(board, "X")
        fields = make_list_of_free_fields(board)
        if len(fields) == 0:
            break
    if victory:
        print("You won!")
    elif defeat:
        display_board(board)
        print("You lost.")
    else:
        display_board(board)
        print("Tie.")

if __name__ == "__main__":
    main()