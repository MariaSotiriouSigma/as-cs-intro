import pygame
import minesweepergraphics
import random
import sys


WINDOW_SIZE = 600
BOARD_WINDOW_SIZE=500
WHITE = (255, 255, 255)
BLUE = (0, 128, 255)
DARK_GREY=(64, 64,64)
GREY = (169, 169, 169)
GREEN=(0,255,0)
RED=(255,0,0)
CYAN=(0,255,255,255)
PURPLE=(160,32,240,255)
YELLOW=(255,255,0,255)
ORANGE=(255,165,0,255)
CELL_SIZE =0
TOTAL_CELL = 0
FLAG_TOP =0

pygame.init()

window = pygame.display.set_mode((WINDOW_SIZE, WINDOW_SIZE))
pygame.display.set_caption('MINESWEEPER GAME')
#fonts:
font_button=pygame.font.Font(None,30)
text_font=pygame.font.Font(None,25)
font_for_time=pygame.font.Font(None,36)
font_for_cell=pygame.font.Font(None,15)
game_running = True

def split_text(instructions_text,font_for_cell, BOARD_WINDOW_SIZE):
    lines = []
    line_now = ""
    for i in instructions_text.split():
        test_line = line_now + (" " +i if line_now else i)
        if font_for_cell.size(test_line)[0] <=(BOARD_WINDOW_SIZE-150):
            line_now = test_line
        else:
            lines.append(line_now)
            line_now=i
    if line_now:
        lines.append(line_now)
    return lines

def read_high_score():
    try:
        with open("highscore.txt", "r") as file:
            return int(file.read())
    except:
        return None

def write_highscore(new_score):
    with open("highscore.txt", "w") as file:
        file.write(str(new_score))
def display_highscore(highscore,window):
    highscore_text = f"High Score: {highscore} s"
    highscore_surface = font_for_time.render(highscore_text, True, (0, 0, 0))
    window.blit(highscore_surface, (200,500))
class Button:
    def __init__(self, text, a, b, w, h, color, hover_color, action=None):
        self.text = text
        self.rect = pygame.Rect(a, b, w, h)
        self.color = color
        self.hover_color = hover_color
        self.action = action

    def draw(self, screen):
        mouse_pos = pygame.mouse.get_pos()
        if self.rect.collidepoint(mouse_pos):
            pygame.draw.rect(screen, self.hover_color, self.rect)
        else:
            pygame.draw.rect(screen, self.color, self.rect)
        text_surface = font_button.render(self.text, True, GREY)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)

    def is_clicked(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(pygame.mouse.get_pos()):
                if self.action:
                    self.action()


# Function to show the splash screen
def home_screen(window,BLUE,RED):
    high_score = read_high_score()
    home_running = True
    start_button = Button("Start Game", 225, 150, 150, 80, BLUE, (0, 100, 255), lambda: select_difficulty(window,YELLOW,ORANGE,RED))
    instructions_button = Button("Instructions", 225, 280, 150, 80, BLUE, (0, 100, 255), lambda: instructions_window(window))
    quit_button = Button("Quit", 225, 410, 150, 80, RED, (255,0,0), quit_game)

    while home_running:
        window.fill(WHITE)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                home_running = False
            start_button.is_clicked(event)
            instructions_button.is_clicked(event)
            quit_button.is_clicked(event)

        start_button.draw(window)
        instructions_button.draw(window)
        quit_button.draw(window)

        if high_score is not None:
            highscore=read_high_score()
            display_highscore(highscore,window)

        pygame.display.flip()
def select_difficulty(window,YELLOW,ORANGE,RED):
    select_running=True
    beginner_button = Button("Beginner", 225, 150, 150, 80,YELLOW, (255,240,0,255),lambda: main(9, GREY, DARK_GREY,9))
    intermediate_button = Button("Intermediate", 225, 280, 150, 80,ORANGE, (230,0,0,210),lambda: main(50, GREY, DARK_GREY,16))
    expert_button = Button("Expert", 225, 410, 150, 80, RED, (240,15,0),lambda: main(75, GREY, DARK_GREY,25) )

    while select_running:
        window.fill(WHITE)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                select_running = False
            beginner_button.is_clicked(event)
            intermediate_button.is_clicked(event)
            expert_button.is_clicked(event)

        beginner_button.draw(window)
        intermediate_button.draw(window)
        expert_button.draw(window)
        pygame.display.flip()
def main(bombs,GREY,DARK_GREY,grid_size):
    CELL_SIZE = (BOARD_WINDOW_SIZE // grid_size)
    TOTAL_CELL = CELL_SIZE + 1
    FLAG_TOP = (BOARD_WINDOW_SIZE // 9) - 30
    count=0
    try:
        flag = pygame.image.load(r"C:\Users\sigou\Downloads\Screenshot 2025-01-06 221956.png")
        flag = pygame.transform.scale(flag, (CELL_SIZE, CELL_SIZE))
    except Exception:
        # fallback: create a simple placeholder surface if image not found
        flag = pygame.Surface((CELL_SIZE, CELL_SIZE))
        flag.fill((255, 0, 0))
    display_flag=bombs
    safe_click=True

    def safe_click_sub(row, col):
        if  board[row][col].numsurb==-1:
            bomb_cells.remove((row, col))
            bomb_cells.append(random.choice([(r, c) for r in range(grid_size) for c in range(grid_size) if (r, c) not in bomb_cells]))
    class Cell:
        def __init__(self):
            self.clicked = False
            self.numsurb = 0

        def findnumsurb(self, board, row, col, checktarget, grid_size):
            self.numsurb = minesweepergraphics.checkbombs(board, row, col, checktarget, grid_size)

    board = [[Cell() for _ in range(grid_size)] for _ in range(grid_size)]
    show_board=[["e" for _ in range(grid_size)] for _ in range(grid_size)]
    pygame.init()
    window = pygame.display.set_mode((600, 600))
    clock = pygame.time.Clock()
    pygame.font.init()


    bomb_cells=random.sample([(row,col) for row in range(grid_size) for col in range(grid_size)],bombs)

    checktarget=bomb_cells
    for row in range(grid_size):
        for col in range(grid_size):
            board[row][col].findnumsurb(board,row,col,checktarget,grid_size)
    for row, col in bomb_cells:
        board[row][col].numsurb =-1
    run = True
    start_ticks=pygame.time.get_ticks()
    while run:
        clock.tick(100)
        TIMEREVENT = pygame.USEREVENT + 1
        for event in pygame.event.get():
             if event.type == pygame.QUIT:
                 run = False
             elif event.type == TIMEREVENT:
                 print('Timer Event')
             elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button==1:
                    mouse_x, mouse_y = event.pos
                if 0 <= (mouse_x - 50) < BOARD_WINDOW_SIZE and 0 <= (mouse_y - 50) < BOARD_WINDOW_SIZE:
                    row = ((mouse_y - 50) // TOTAL_CELL)
                    col = ((mouse_x - 50) // TOTAL_CELL)
                    if 0 <= row < grid_size and 0 <= col < grid_size:
                            show_board[row][col]="flag"
                            if board[row][col].numsurb==-1:
                                display_flag-=1
                elif event.button==3:
                    mouse_x, mouse_y = event.pos
                    print(mouse_x,mouse_y)
                    if 0 <= (mouse_x - 50) < BOARD_WINDOW_SIZE and 0 <= (mouse_y - 50) < BOARD_WINDOW_SIZE:
                        row=((mouse_y-50)//TOTAL_CELL)
                        col =((mouse_x-50)//TOTAL_CELL)
                        if 0 <= row < grid_size and 0 <= col < grid_size:
                                if safe_click==True:
                                   safe_click_sub(row, col)
                                   safe_click = False
                                if show_board[row][col] == "flag" and board[row][col].numsurb!=-1:
                                   show_board[row][col] = "e"
                                   continue
                                if show_board[row][col] == "flag" and board[row][col].numsurb==-1:
                                   show_board[row][col] = "e"
                                   display_flag += 1
                                   continue
                                if not  board[row][col].clicked:
                                 board[row][col].clicked=True
                                 show_board[row][col]="f"
                                 print(row,col)
                                 count=count+1
                                 if board[row][col].numsurb==0:
                                     show_board,count = minesweepergraphics.clearnearby(board, show_board, row, col,count)
                                     for ix, rowOfCells in enumerate(show_board):
                                         for iy, char in enumerate(rowOfCells):
                                             if char != "e":
                                                 board[ix][iy].clicked = True
                                                 if board[ix][iy].numsurb!=0:
                                                     num_on_cell = font_for_cell.render(str(board[ix][iy].numsurb), True,(255, 255, 255))
                                                     x_of_num = 50 + ix * TOTAL_CELL + (TOTAL_CELL - (num_on_cell.get_width())) // 2
                                                     y_of_num = 50 + iy * TOTAL_CELL + (TOTAL_CELL - (num_on_cell.get_height())) // 2
                                                     window.blit(num_on_cell, (x_of_num, y_of_num))
                                 if board[row][col].numsurb == -1:
                                         lose(window, CYAN, BLUE, RED, WHITE)
                                         break
                if count == ((grid_size * grid_size) - bombs) or display_flag==0:
                    print("You win")
                    win(time_game,window,WHITE,BLUE,DARK_GREY)
                    break
        """  board[row][col].findnumsurb(board, row, col, checktarget,grid_size)"""
        time_game=(pygame.time.get_ticks()-start_ticks)//1000
        timer_numbers=f"Timer: {time_game} s"
        window.fill(0)
        appearance_timer=font_for_time.render(timer_numbers,True,(255,255,255))
        x_of_timer=(WINDOW_SIZE-BOARD_WINDOW_SIZE)//2
        window.blit(appearance_timer,(x_of_timer,10))

        new_flag = pygame.transform.scale(flag, (FLAG_TOP,FLAG_TOP))
        flag_text = f": {display_flag}"
        x_flag = (WINDOW_SIZE - BOARD_WINDOW_SIZE) // 2 + 350
        window.blit(new_flag, (x_flag, 10))
        flag_count_surface = font_for_time.render(flag_text, True, (255, 255, 255))
        window.blit(flag_count_surface, (x_flag + CELL_SIZE,10))
        for iy, rowOfCells in enumerate(board):
            for ix, cell in enumerate(rowOfCells):
                if cell.clicked:
                    color=DARK_GREY
                else:
                    color =GREY
                pygame.draw.rect(window, color, (ix*TOTAL_CELL + 50, iy*TOTAL_CELL + 50, CELL_SIZE, CELL_SIZE))
                if cell.clicked and cell.numsurb>0 :
                    num_on_cell=font_for_cell.render(str(cell.numsurb),True,(255,255,255))
                    x_of_num=50+ix*TOTAL_CELL+(TOTAL_CELL-(num_on_cell.get_width()))//2
                    y_of_num = 50 + iy*TOTAL_CELL + (TOTAL_CELL - (num_on_cell.get_height()))// 2
                    window.blit(num_on_cell,(x_of_num,y_of_num))
        for row in range(grid_size):
             for col in range(grid_size):
                if show_board[row][col] == "flag":
                    flag_x = 50 + col * TOTAL_CELL
                    flag_y = 50 + row * TOTAL_CELL
                    window.blit(flag, (flag_x, flag_y))

        pygame.display.flip()
    pygame.quit()
    sys.exit()
def instructions_window(window):
    instructions_running = True
    home_button = Button("HOME SCREEN", 200, 530, 200, 40, BLUE, (0, 100, 255),lambda: home_screen(window,BLUE,RED))

    while instructions_running:
        window.fill(WHITE)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                instructions_running = False
            home_button.is_clicked(event)

        instructions_title =font_for_time.render("INSTRUCTIONS:", True, (0, 0, 0))
        window.blit(instructions_title, (50, 10))

        instructions_text = (
                                             "Mines are hidden in a grid of squares. "
                                             "Safe squares have numbers telling you how many mines touch the square."
                                             "You can use the number clues to solve the game by opening all of the safe squares."
                                             "If you click on a mine you lose the game! Windows Minesweeper always makes the first click safe."
                                             "You open squares with the right mouse button and put flags on mines with the left mouse button. "
                                             "Pressing the left mouse button again changes your flag into a question mark. "
                                             "When you open a square that does not touch any mines, it will be empty and the adjacent squares will automatically open, until surrounding squares contain numbers. "
                                             "A common strategy for starting games is to randomly click until you get a big opening with lots of numbers. "
                                             "If you flag all of the mines, or open all cells except mines, you win!"
                                             "The three difficulty levels are Beginner, Intermediate and Expert. The game ends when all safe squares have been opened. "
                                             "A counter shows the number of mines without flags, and a clock shows your time in seconds, and you also have a high score.")
        split_instructions=split_text(instructions_text,font_for_cell,BOARD_WINDOW_SIZE)
        y_coordinate = 60  # Start position for the first line
        for line in split_instructions:
            instructions_line =text_font.render(line, True, (0, 0, 0))
            window.blit(instructions_line, (25, y_coordinate))
            y_coordinate += instructions_line.get_height()


        home_button.draw(window)
        pygame.display.flip()
def quit_game():
     pygame.quit()
     sys.exit()
def win(time_game,window,WHITE,BLUE,DARK_GREY):
    win_running = True

    now_high_score = read_high_score()
    if now_high_score is None or time_game < now_high_score:
        write_highscore(time_game)
        now_high_score = time_game

    replay_button = Button("Play Again", 240, 180, 120, 80,BLUE, (0, 120, 255), lambda:select_difficulty(window,YELLOW,ORANGE,RED))
    quit_button = Button("Quit", 240, 300, 120, 80,DARK_GREY, (64,80,80), quit_game)

    while win_running:
        window.fill(WHITE)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                win_running = False
            replay_button.is_clicked(event)
            quit_button.is_clicked(event)

        win_text = font_for_time.render(f"YOU WIN! Time:{time_game}", True,PURPLE)
        window.blit(win_text, (240, 40))
        display_highscore(now_high_score,window)
        replay_button.draw(window)
        quit_button.draw(window)

        pygame.display.flip()

def lose(window,CYAN,BLUE,RED,WHITE):
    lose_running = True
    replay_button = Button("Play Again", 240, 180, 120, 80,CYAN, (0, 240,255, 255), lambda:select_difficulty(window,YELLOW,ORANGE,RED))
    quit_button = Button("Quit", 240, 300, 120, 80,BLUE, (0,15,255), quit_game)

    while lose_running:
        window.fill(WHITE)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                lose_running = False
            replay_button.is_clicked(event)
            quit_button.is_clicked(event)

        lose_message = font_for_time.render("YOU LOST!", True,RED)
        window.blit(lose_message, (240, 40))

        replay_button.draw(window)
        quit_button.draw(window)

        pygame.display.flip()

if __name__ == "__main__":
    home_screen(window,BLUE,RED)



