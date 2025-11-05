
import pygame

def checkbombs(board, row, col, checktarget,grid_size):
    numsur = 0
    endrow = grid_size - 1
    endcol = grid_size - 1
    surrounding = [(-1,0),(1,0),(0,-1),(0,1),(1, 1), (1, -1), (-1, -1), (-1, 1)]
    for (r, c) in surrounding:
        rowr = row + r
        colc = col + c
        if 0 <= rowr <= endrow and 0 <= colc <= endcol:
         present=(rowr,colc) in checktarget
         if present==True:
             numsur += 1
    return numsur
    pass

def generate_num(board,checktarget):
    for i in range(0, len(board)):
        for j in range(0, len(board[0])):
            if board[i][j] not in checktarget :
                row = i
                col = j
                numsur = checkbombs(board, row, col, checktarget)
    return numsur
    pass

def clearnearby(board,show_board,row,col,count):
    endrow = len(board) - 1
    endcol = len(board[0]) - 1
    checklist = [[row, col]]
    while checklist != []:
        Row, Col = checklist[0][0], checklist[0][1]
        if show_board[Row][Col] == "e":
             show_board[Row - 1][Col] = board[Row - 1][Col]
             count+=1
        if board[Row][Col].numsurb==0:
             if Row != 0 and Col != 0:
                 if board[Row - 1][Col - 1].numsurb !=-1 and show_board[Row - 1][Col-1]=="e":
                    checklist.append([Row - 1, Col - 1])
                    show_board[Row - 1][Col-1] = board[Row - 1][Col]
                    count+=1
             if Row != 0:
                 if board[Row - 1][Col].numsurb !=-1 and show_board[Row - 1][Col]=="e":
                    checklist.append([Row - 1, Col])
                    show_board[Row - 1][Col] = board[Row - 1][Col]
                    count+=1
             if Row != 0 and Col != endcol:
                 if board[Row - 1][Col + 1].numsurb!=-1 and show_board[Row - 1][Col + 1] == 'e':
                    checklist.append([Row - 1, Col + 1])
                    show_board[Row - 1][Col + 1] = board[Row - 1][Col + 1]
                    count += 1
             if Col != 0:
                 if board[Row][Col - 1].numsurb!=-1 and show_board[Row][Col - 1] == 'e':
                    checklist.append([Row, Col - 1])
                    show_board[Row][Col - 1] = board[Row][Col - 1]
                    count += 1
             if Col != endcol:
                 if board[Row][Col + 1].numsurb!=-1 and show_board[Row][Col + 1] == 'e':
                    checklist.append([Row, Col + 1])
                    show_board[Row][Col + 1] = board[Row][Col + 1]
                    count += 1
             if Row != endrow and Col != 0:
                 if board[Row + 1][Col - 1].numsurb!=-1 and show_board[Row + 1][Col - 1] == 'e':
                    checklist.append([Row + 1, Col - 1])
                    show_board[Row + 1][Col - 1] = board[Row + 1][Col - 1]
                    count += 1
             if Row != endrow:
                 if board[Row + 1][Col].numsurb!=-1 and show_board[Row + 1][Col] == 'e':
                     checklist.append([Row + 1, Col])
                     show_board[Row + 1][Col] = board[Row + 1][Col]
                     count += 1
             if Row != endrow and Col != endcol:
                 if board[Row + 1][Col + 1].numsurb!=-1 and show_board[Row + 1][Col + 1] == 'e':
                     checklist.append([Row + 1, Col + 1])
                     show_board[Row + 1][Col + 1] = board[Row + 1][Col + 1]
                     count += 1
        else:
            pass
        checklist.pop(0)
    return show_board,count