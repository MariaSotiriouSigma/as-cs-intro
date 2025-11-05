import time
import random

'''difficulty = 
#bombnum 
neededbombnum
numsur 
endrow
endcol
checktarget
row 
col 
board
show_board
diagonals 
rowr
colc
inputrownum
inputcolnum
flaginput
flagchoice
end
win 
starttime
endtime
timetaken
Row 
Col 
countemptycells
countflags
flagsleft'''


def getdifficulty():
    print('1-begginer')
    print('2-medium')
    print('3-expert')
    difficulty = int(input('enter difficulty (1,2,3):'))
    while difficulty < 0 or difficulty > 3:
        print('invalid')
        difficulty = int(input('enter difficulty (1,2,3):'))
    if difficulty==1:
        size=9
        number_of_bombs=9
    elif difficulty==2:
        size=16
        number_of_bombs=60
    elif difficulty==3:
        size=25
        number_of_bombs=75
    return  size, number_of_bombs


def display_board(board):
    for row in board:
        for item in row:
            print(item, end=" ")
        print()


def checksurcells(board, row, col, checktarget):
    numsur = 0
    endrow = len(board) - 1
    endcol = len(board[0]) - 1
    for R in range(0, endrow + 1):
        if R == row + 1 or R == row - 1:
            if board[R][col] == checktarget:
                numsur += 1
    for C in range(0, endcol + 1):
        if C == col + 1 or C == col - 1:
            if board[row][C] == checktarget:
                numsur += 1
    # check diagonals
    diagonals = [[1, 1], [1, -1], [-1, -1], [-1, 1]]
    for r, c in diagonals:
        rowr = row + r
        colc = col + c
        if 0 <= rowr <= endrow and 0 <= colc <= endcol:
            if board[rowr][colc]  == checktarget:
                numsur += 1
    return numsur


def generate_num(board):
    checktarget="b"
    for i in range(0, len(board)):
        for j in range(0, len(board[0])):
            if board[i][j] == '0':
                row = i
                col = j
                numsur = checksurcells(board, row, col, checktarget)
                board[i][j] = str(numsur)
    return board


def firstinput(show_board, board, neededbombnum):
    # if first move is bomb regenerate board
    inputrownum = int(input("Row number: "))
    inputcolnum = int(input("Column number: "))
    while inputrownum < 0 or inputrownum >= len(board) or inputcolnum < 0 or inputcolnum >= len(board[0]):
        print("invalid")
        inputrownum = int(input("Row number: "))
        inputcolnum = int(input("Column number: "))
    if board[inputrownum][inputcolnum] == 'b':
        print('first move is bomb , regenerate board')
        board = [['0' for x in range(len(board[0]))] for y in range(len(board))]
        show_board = [['e' for x in range(len(board[0]))] for y in range(len(board))]
        board = generate_num(board)
    elif board[inputrownum][inputcolnum] != 'b':
        show_board[inputrownum][inputcolnum] = board[inputrownum][inputcolnum]
        if board[inputrownum][inputcolnum] == '0':
            show_board = clearnearby(show_board, board, inputrownum, inputcolnum)
    return show_board, board


def userinput(show_board, board, end, win):
    flaginput = input('flag?(Y/N)')
    while flaginput != 'Y' and flaginput != 'N':
        print('invalid')
        flaginput = input('flag?(Y/N)')
    if flaginput == 'Y':
        flagchoice = True
    elif flaginput == 'N':
        flagchoice = False
    inputrownum = int(input("Row number: "))
    inputcolnum = int(input("Column number: "))
    while inputrownum < 0 or inputrownum >= len(board) or inputcolnum < 0 or inputcolnum >= len(board[0]):
        print("invalid")
        inputrownum = int(input("Row number: "))
        inputcolnum = int(input("Column number: "))
    if board[inputrownum][inputcolnum] == 'b' and flagchoice == False:
        end = True
        win = False
    elif board[inputrownum][inputcolnum] != 'b' and flagchoice == False:
        show_board[inputrownum][inputcolnum] = board[inputrownum][inputcolnum]
        if board[inputrownum][inputcolnum] == '0':
            show_board = clearnearby(show_board, board, inputrownum, inputcolnum)
    elif flagchoice == True:
        if show_board[inputrownum][inputcolnum] == 'e':
            show_board[inputrownum][inputcolnum] = 'f'
        if show_board[inputrownum][inputcolnum] == 'f':
            show_board[inputrownum][inputcolnum] == 'e'
        else:
            print('invalid')
            print('you cannot place a flag here')
            inputrownum = int(input("Row number: "))
            inputcolnum = int(input("Column number: "))
            while inputrownum < 0 or inputrownum >= len(board) or inputcolnum < 0 or inputcolnum >= len(board[0]):
                print("invalid")
                inputrownum = int(input("Row number: "))
                inputcolnum = int(input("Column number: "))
    return show_board, board, end, win


def clearnearby(show_board, board, row, col):
    endrow = len(board) - 1
    endcol = len(board[0]) - 1
    checklist = [[row, col]]
    while checklist != []:
        Row, Col = checklist[0][0], checklist[0][1]
        if Row != 0 and Col != 0:
            if board[Row - 1][Col - 1] == '0' and show_board[Row - 1][Col - 1] == 'e':
                checklist.append([Row - 1, Col - 1])
            show_board[Row - 1][Col - 1] = board[Row - 1][Col - 1]
        if Row != 0:
            if board[Row - 1][Col] == '0' and show_board[Row - 1][Col] == 'e':
                checklist.append([Row - 1, Col])
            show_board[Row - 1][Col] = board[Row - 1][Col]
        if Row != 0 and Col != endcol:
            if board[Row - 1][Col + 1] == '0' and show_board[Row - 1][Col + 1] == 'e':
                checklist.append([Row - 1, Col + 1])
            show_board[Row - 1][Col + 1] = board[Row - 1][Col + 1]
        if Col != 0:
            if board[Row][Col - 1] == '0' and show_board[Row][Col - 1] == 'e':
                checklist.append([Row, Col - 1])
            show_board[Row][Col - 1] = board[Row][Col - 1]
        if Col != endcol:
            if board[Row][Col + 1] == '0' and show_board[Row][Col + 1] == 'e':
                checklist.append([Row, Col + 1])
            show_board[Row][Col + 1] = board[Row][Col + 1]
        if Row != endrow and Col != 0:
            if board[Row + 1][Col - 1] == '0' and show_board[Row + 1][Col - 1] == 'e':
                checklist.append([Row + 1, Col - 1])
            show_board[Row + 1][Col - 1] = board[Row + 1][Col - 1]
        if Row != endrow:
            if board[Row + 1][Col] == '0' and show_board[Row + 1][Col] == 'e':
                checklist.append([Row + 1, Col])
            show_board[Row + 1][Col] = board[Row + 1][Col]
        if Row != endrow and Col != endcol:
            if board[Row + 1][Col + 1] == '0' and show_board[Row + 1][Col + 1] == 'e':
                checklist.append([Row + 1, Col + 1])
            show_board[Row + 1][Col + 1] = board[Row + 1][Col + 1]
        checklist.pop(0)
    return show_board


def generate_the_board(size, number_of_bombs):
    board = []
    show_board = []
    for i in range(size):
        row = []
        for y in range(size):
            row.append("0")
        board.append(row)

    for i in range(number_of_bombs):
        x = random.randint(0, size - 1)
        y = random.randint(0, size - 1)
        while board[x][y] != "0":
            x = random.randint(0, size - 1)
            y = random.randint(0, size - 1)
        board[x][y] = "b"
    return board


def main():
    starttime = time.time()
    show_board, board = firstinput(show_board, board, neededbombnum)
    display_board(show_board)
    while end == False:
        show_board, board, end, win = userinput(show_board, board, end, win)
        display_board(show_board)
        countemptycells = 0
        countflags = 0
        for i in range(len(show_board)):
            for j in range(len(show_board[0])):
                if show_board[i][j] == 'e':
                    countemptycells += 1
                if show_board[i][j] == 'f':
                    countflags += 1
        if countemptycells == 0:
            win = True
            end = True
        if end == False:
            flagsleft = neededbombnum - countflags
            print('flags left: ', flagsleft)
    print('end')
    if win == True:
        print('you win!')
    if win == False:
        print('you lose!')
        display_board(board)
    endtime = time.time()
    timetaken = endtime - starttime
    print('you used ', timetaken, ' seconds')

"""size, number_of_bombs=getdifficulty()
field = generate_the_board(size,number_of_bombs)
display_board(field)"""
'''start = time.time()

end = time.time()
timetaken = end - start'''

