def initialiseBoard():
    """Initialize the game board with empty squares."""
    board = []
    # Create a 4x4 board filled with '.' to represent empty cells
    for i in range(4):
        row = ['.'] * 4  # Start with 4 empty cells in each row
        board.append(row)
    return board
def printBoard(board):
    """print the current board"""
    print(" 0123")
    i=0
    for row in board:
        print(str(i),end="")##not change the line
        i=i+1
        for chess in row:         
            print(str(chess),end="")
        print()##change the line
def makeMove(board, row, col, player):
    """change the flag of postion""" 
    if board[row][col]!=".":
        return False##check whether available or not
    else:
        board[row][col]=player
        ##put the chess
        if row-2>=0 and board[row-2][col]==player and board[row-1][col]!=".":
            board[row-1][col]=player
        if row+2<4 and board[row+2][col]==player and board[row+1][col]!=".":
            board[row+1][col]=player
        if col-2>=0 and board[row][col-2]==player and board[row][col-1]!=".":
            board[row][col-1]=player
        if col+2<4 and board[row][col+2]==player and board[row][col+1]!=".":
            board[row][col+1]=player
        if row-2>=0 and col-2>=0 and board[row-2][col-2]==player and board[row-1][col-1]!=".":
            board[row-1][col-1]=player
        if row-2>=0 and col+2<4 and board[row-2][col+2]==player and board[row-1][col+1]!=".":
            board[row-1][col+1]=player
        if row+2<4 and col-2>=0 and board[row+2][col-2]==player and board[row+1][col-1]!=".":
            board[row+1][col-1]=player
        if row+2<4 and col+2<4 and board[row+2][col+2]==player and board[row+1][col+1]!=".":
            board[row+1][col+1]=player##flip the between
        return True
def checkValidMove(board, row, col):
    """check the postion are available or not"""
    if row>=0 and row <=3 and col>=0 and col<=3 and board[row][col]==".":##check the range
        return True
    else:
        return False
def checkWinner(board, player):
    """to check the sign of player are winner or not"""
    win=False
    for i in range(4):
        if board[i][0]==board[i][1] and board[i][1]==board[i][2] and board[i][2]==board[i][3] and board[i][3]==player:
            win=True
        
    for j in range(4):
        if board[0][j]==board[1][j] and board[1][j]==board[2][j] and board[2][j]==board[3][j] and board[3][j]==player:##check the line
                win=True
    if board[0][0]==player and board[1][1]==player and board[2][2]==player and board[3][3]==player:
        win=True
    if board[0][3]==player and board[1][2]==player and board[2][1]==player and board[3][0]==player:##check the diagonal
        win=True
    return win
def checkDraw(board):
    """check filled and draw or not"""
    draw=False
    filled=True
    for i in range(4):
        for j in range(4):
            if board[i][j]==".":
                filled=False##traversal the board
    if filled==True and checkWinner(board,"X")==False and checkWinner(board,"O")==False:
        return True##check draw
    else:
        return False
def getComputerMove(board, player, opponent, mode):
    """let the PC choice a postion to put"""
    if mode=="novice":
        for i in range(4):
            for j in range(4):
                if checkValidMove(board, i, j):##check the first available postion
                    makeMove(board, i, j, "X")##call the function of makeMove
                    ##printf("(%s,%s)",i,j)
                    return (i,j)
        return None
    elif mode=="expert":
        for i in range(4):
            for j in range(4):
                if checkValidMove(board, i, j):
                    temp=[]
                    for row in board:
                        new_row=[]
                        for each in row:
                            new_row.append(each)
                        temp.append(new_row)##creat a new board same as before to try
                    makeMove(temp, i, j, "X")
                    if checkWinner(temp, "X"):
                        makeMove(board, i, j, "X")##find a way to win
                        ##printf("(%s,%s)",i,j)
                        return (i,j)
        for i in range(4):
            for j in range(4):
                if checkValidMove(board, i, j):
                    temp=[]
                    for row in board:
                        new_row=[]
                        for each in row:
                            new_row.append(each)
                        temp.append(new_row)## creat a new to try
                    makeMove(temp, i, j, "O")
                    if checkWinner(temp, "O"):##find the way that human can win
                        makeMove(board, i, j, "X")##prevent the human to win
                        ##printf("(%s,%s)",i,j)
                        return (i,j)
        for i in range(4):
            for j in range(4):
                if checkValidMove(board, i, j):
                    makeMove(board, i, j, "X")##choice the first available to put
                        ##printf("(%s,%s)",i,j)
                    return (i,j)

def main():
    """the main program,the loop of game"""
    board=initialiseBoard()
    human="O"
    PC="X"
    current_player=human##who's turn
    over_flag=False##check the game whether finish or not
    while not over_flag:
        if current_player==human:
            print("It is your turn")
            print("please enter the postion")
            input_check=False
            while not input_check:
                try:##check the input whether available or not
                    row=int(input("please enter the row number"))
                    col=int(input("please enter the col number"))
                    assert checkValidMove(board, row, col)
                    input_check=True
                    makeMove(board, row, col, human)
                    printBoard(board)
                except Exception as error:
                    print(error)
            if checkWinner(board, human):
                print("you are the winner")
                over_flag=True
            elif checkDraw(board):
                print("It is draw")
                over_flag=True
            else:##if human not win or draw then change the turn
                current_player=PC
                print("It is the turn of PC")
                mode=input("choice the mode(novice or expert)")
                getComputerMove(board, PC, human, mode)##call the function to let PC move
                printBoard(board)
                if checkWinner(board, PC):
                    print("PC is the winner")
                    over_flag=True
                elif checkDraw(board):
                    print("It is draw")
                    over_flag=True
                else:##if PC not win or draw then change the turn
                    current_player=human


main()##start
                 








            





    
