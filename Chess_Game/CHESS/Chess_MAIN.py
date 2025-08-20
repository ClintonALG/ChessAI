
#==========================================================================================

import pygame as p
import Chess_Building
import AI_Mode
import sys

#==========================================================================================

WIDTH = HEIGHT = 600
DIMENSION = 8
SQ_SIZE = HEIGHT/DIMENSION
MAX_FPS = 100
IMAGES = {}

#==========================================================================================

def load_Images():
    names = ["bR","bN","bB","bQ","bK","bp","wQ","wK","wB","wN","wR","wp"]
    for name in names:
        IMAGES[name] = p.transform.scale(p.image.load('images/'+name+'.png'),(SQ_SIZE,SQ_SIZE))
        

    '''
    IMAGES['bK'] = p.image.load("images/bK.png")
    IMAGES['bQ'] = p.image.load("images/bQ.png")
    IMAGES['bB'] = p.image.load("images/bB.png")
    IMAGES['bN'] = p.image.load("images/bN.png")
    IMAGES['bR'] = p.image.load("images/bR.png")
    IMAGES['bp'] = p.image.load("images/bp.png")
    IMAGES['wK'] = p.image.load("images/wK.png")
    IMAGES['wQ'] = p.image.load("images/wQ.png")
    IMAGES['wB'] = p.image.load("images/wB.png")
    IMAGES['wN'] = p.image.load("images/wN.png")
    IMAGES['wR'] = p.image.load("images/wR.png")
    IMAGES['wp'] = p.image.load("images/wp.png")
    '''

#==========================================================================================

def button(screen, text, x, y, w, h, inactive_color, active_color, action=None):
    mouse = p.mouse.get_pos()
    click = p.mouse.get_pressed()

    if x + w > mouse[0] > x and y + h > mouse[1] > y:
        p.draw.rect(screen, active_color, (x, y, w, h))
        if click[0] == 1 and action is not None:
            return action
    else:
        p.draw.rect(screen, inactive_color, (x, y, w, h))

    small_text = p.font.SysFont("arial", 20)
    text_surf = small_text.render(text, True, p.Color("black"))
    text_rect = text_surf.get_rect(center=((x + (w / 2)), (y + (h / 2))))
    screen.blit(text_surf, text_rect)

def menu(screen):
    large_text = p.font.SysFont("arial", 50)
    title_text = large_text.render("Che do choi", True, p.Color("black"))

    while True:
        screen.fill(p.Color("white"))

        # Hien thi tieu de "Che do choi"
        screen.blit(title_text, (WIDTH // 2 - title_text.get_width() // 2, HEIGHT // 2 - 150))

        action = button(screen, "Choi voi Nguoi", WIDTH // 2 - 100, HEIGHT // 2 - 50, 200, 50, p.Color("light gray"), p.Color("gray"), "PLAYER")
        if action:
            return action

        action = button(screen, "Choi voi May", WIDTH // 2 - 100, HEIGHT // 2 + 50, 200, 50, p.Color("light gray"), p.Color("gray"), "COMPUTER")
        if action:
            return action

        action = button(screen, "Tap Choi", WIDTH // 2 - 100, HEIGHT // 2 + 100, 200, 50, p.Color("light gray"), p.Color("gray"), "NewPlayer")
        if action:
            return action

        for e in p.event.get():
            if e.type == p.QUIT:
                p.quit()
                quit()

        p.display.flip()


#================================================================================================================= 
#================================================================================================================= 

def main():
    
    p.init()
    screen = p.display.set_mode((WIDTH,HEIGHT))
    clock = p.time.Clock()
    screen.fill(p.Color("white"))
    gs = Chess_Building.Game_State()
    valid_Moves = gs.get_Valid_Moves()
    move_Made = False
    animate = False
    print(gs.board)
    load_Images()
    
    running = True
    GAME_OVER = False

    sq_Selected = () 
    player_Click = []
    
    # player_One = True
    # player_Two = False

    # Hiển thị menu và chọn chế độ chơi
    mode = menu(screen)
    lv = 2;
    if mode == "PLAYER":
        player_One = True
        player_Two = True
    elif mode == "COMPUTER":
        player_One = True
        player_Two = False
    else:
        player_One = False
        player_Two = False
        lv = 1;

    #=========================================================================
    while running:
        human_Turn = (gs.White_To_Move and player_One) or (not gs.White_To_Move and player_Two)
        for e in p.event.get():
            if  e.type == p.QUIT:
                running = False
            elif e.type == p.MOUSEBUTTONDOWN:
                if not GAME_OVER and human_Turn:    
                    location = p.mouse.get_pos()
                    col = int(location[0]//SQ_SIZE)
                    row = int(location[1]//SQ_SIZE)
                    if sq_Selected == (row, col):
                        sq_Selected = ()
                        player_Click = []
                    else:    
                        sq_Selected = (row, col)
                        player_Click.append(sq_Selected)
                    if len(player_Click) == 2:
                        move = Chess_Building.Move(player_Click[0], player_Click[1], gs.board) 
                        for i in range(len(valid_Moves)):
                            if move == valid_Moves[i]:
                                gs.make_Move(valid_Moves[i])
                                move_Made = True
                                animate = True
                                sq_Selected = ()
                                player_Click = []
                        if not move_Made:
                            player_Click = [sq_Selected]
                    
            elif e.type == p.KEYDOWN:
                if e.key == p.K_z:
                    if player_Two == False:
                        gs.re_Move()
                    gs.re_Move()
                    move_Made = True
                    animate = False
                    GAME_OVER = False
                    #Xóa trên command promd
                    if mode == "PLAYER":
                        sys.stdout.write("\033[F\033[K")
                    else: 
                        sys.stdout.write("\033[F\033[K\033[F\033[K")
                    
                    sys.stdout.flush()
                    
                if e.key == p.K_q:
                    gs = Chess_Building.Game_State()
                    valid_Moves = gs.get_Valid_Moves()
                    sq_Selected = ()
                    player_Click = []
                    move_Made = False
                    animate = False
                    GAME_OVER = False
                if e.key == p.K_d:
                    gs.DRAW = True
                if e.key == p.K_f:
                    gs.CHECKMATE = True
        #chơi với máy
        if not GAME_OVER and not human_Turn:   
            move = AI_Mode.find_Best_Move(gs, valid_Moves, lv)
            gs.make_Move(move)
            animate = True
            move_Made = True
            p.time.wait(500) 

        if move_Made:
            if animate:
                animation_Move(screen, move, gs.board, clock)
                print(move.get_Chess_Notation())
            valid_Moves = gs.get_Valid_Moves()
            move_Made = False

        draw_GameBoard(screen,gs,valid_Moves,sq_Selected)
        
        gs.is_Checkmated()
        gs.is_DRAW()
        
        if gs.CHECKMATE or gs.DRAW:
            GAME_OVER = True
            text = 'DRAW' if gs.DRAW else 'BLACK WIN' if gs.White_To_Move else 'WHITE WIN'
            draw_Text(screen, text)
        
        p.time.Clock().tick(MAX_FPS)
        p.display.flip()
        
#=================================================================================================================
#=================================================================================================================       

def draw_GameBoard(screen,gs,valid_Moves,sq_Selected):
    draw_Board(screen)
    highlight_SQ(screen, gs,valid_Moves,sq_Selected)
    draw_Pieces(screen,gs.board)

def draw_Board(screen):
    global colors 
    colors = [p.Color("white"),p.Color("dark gray")]
    for i in range(DIMENSION):
        for j in range(DIMENSION):
            color = colors[((i+j)%2)]
            p.draw.rect(screen,color,p.Rect(j*SQ_SIZE,i*SQ_SIZE,SQ_SIZE,SQ_SIZE))

def draw_Pieces(screen,board):    
    for i in range(DIMENSION):
        for j in range(DIMENSION):
            piece = board[i][j]
            if piece != "--":
                screen.blit(IMAGES[piece],p.Rect(j*SQ_SIZE,i*SQ_SIZE,SQ_SIZE,SQ_SIZE))    

def highlight_SQ(screen, gs, valid_Moves, sq_Selected):
    if sq_Selected != ():
        row, col = sq_Selected
        if gs.board[row][col][0] == ('w' if gs.White_To_Move else 'b'):
            
            s = p.Surface((SQ_SIZE,SQ_SIZE))
            s.set_alpha(100)
            s.fill(p.Color('blue'))
            screen.blit(s,(col*SQ_SIZE,row*SQ_SIZE))
            
            s.fill(p.Color('yellow'))
            for move in valid_Moves:
                if move.start_Row == row and move.start_Col == col:
                    screen.blit(s,(SQ_SIZE*move.end_Col,SQ_SIZE*move.end_Row))

def animation_Move(screen, move, board, clock):
    global colors
    dR = move.end_Row - move.start_Row
    dC = move.end_Col - move.start_Col
    frames_perSQ = 10
    frame_Count = (abs(dR)+abs(dC)) * frames_perSQ
    for frame in range(frame_Count+1):
        row,col = (move.start_Row + dR*frame/frame_Count, move.start_Col + dC*frame/frame_Count)
        draw_Board(screen)    
        draw_Pieces(screen,board)
        color = colors[(move.end_Row + move.end_Col)%2]
        end_SQ = p.Rect(move.end_Col*SQ_SIZE, move.end_Row*SQ_SIZE, SQ_SIZE, SQ_SIZE)
        p.draw.rect(screen,color,end_SQ)
        
        if move.piece_Captured != '--':
            screen.blit(IMAGES[move.piece_Captured],end_SQ)
            
        screen.blit(IMAGES[move.piece_Moved], p.Rect(col*SQ_SIZE,row*SQ_SIZE, SQ_SIZE, SQ_SIZE))
        p.display.flip()
        clock.tick(60)
        
def draw_Text(screen, text):
    font =  p.font.SysFont("arial", 100,True,False)
    text_Object = font.render(text, 0, p.Color('gray'))
    text_Location = p.Rect(0,0,WIDTH,HEIGHT).move(WIDTH/2 - text_Object.get_width()/2, HEIGHT/2 - text_Object.get_height()/2)
    screen.blit(text_Object, text_Location)
    text_Object = font.render(text,0,p.Color("yellow"))
    screen.blit(text_Object, text_Location.move(2,2))


#=================================================================================================================
#=================================================================================================================

if __name__ == "__main__":
    main()
    

#=================================================================================================================
#=================================================================================================================
