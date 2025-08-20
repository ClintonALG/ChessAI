#========================================================================================================
#========================================================================================================


class Game_State():
    
    def __init__(self):
        self.board = [
            ["bR","bN","bB","bQ","bK","bB","bN","bR"],
            ["bp","bp","bp","bp","bp","bp","bp","bp"],
            ["--","--","--","--","--","--","--","--"],
            ["--","--","--","--","--","--","--","--"],
            ["--","--","--","--","--","--","--","--"],
            ["--","--","--","--","--","--","--","--"],
            ["wp","wp","wp","wp","wp","wp","wp","wp"],
            ["wR","wN","wB","wQ","wK","wB","wN","wR"],
        ]
        
        self.move_Functions = {'R': self.get_Rook_Moves, 'N': self.get_Knight_Moves, 'B': self.get_Bishop_Moves,
                               'Q': self.get_Queen_Moves, 'K': self.get_King_Moves, 'p': self.get_Pawn_Moves}

        self.White_To_Move = True
        self.move_Log = []
        self.in_Check = False
        self.pins = []
        self.checks = []
        self.CHECKMATE = False
        self.DRAW = False

        self.empassant_Possible = ()
        
        self.While_King_Location = (7,4)
        self.Black_King_Location = (0,4)
        
        self.current_Castling_Right = Castle_Rights(True,True,True,True)
        self.castle_Right_Log = [Castle_Rights(self.current_Castling_Right.wks, self.current_Castling_Right.bks,
                                               self.current_Castling_Right.wqs, self.current_Castling_Right.bqs)]

        
    
    #========================================================================================================

    def make_Move(self, move):
        self.board[move.start_Row][move.start_Col] = "--"
        self.board[move.end_Row][move.end_Col] = move.piece_Moved
        self.move_Log.append(move)
        self.White_To_Move = not self.White_To_Move
        
        if move.piece_Moved == 'wK':
            self.While_King_Location = (move.end_Row,move.end_Col)
        if move.piece_Moved == 'bK':
            self.Black_King_Location = (move.end_Row,move.end_Col)

        if move.is_Pawn_Promotion:
            if (move.piece_Moved[0] == 'w' and move.end_Row == 0) or (move.piece_Moved[0] == 'b' and move.end_Row == 7):
                pieces = ['Q','R','B','N']
                print('Q - Queen')
                print('R - Rook')
                print('B - Bishop')
                print('N - Knight')
                choice = input('Up your Pawn to:').upper()
                while choice not in pieces:
                    print('Fail!!! Pls choose again <3')
                    print('Q - Queen')
                    print('R - Rook')
                    print('B - Bishop')
                    print('N - Knight')
                    choice = input('Up your Pawn to:').upper()
                self.board[move.end_Row][move.end_Col] = move.piece_Moved[0] + choice
            
        if move.is_Empasssant_Move:
            self.board[move.start_Row][move.end_Col] = '--'
            
        if move.piece_Moved[1] == 'p' and abs(move.start_Row - move.end_Row) == 2:
            self.empassant_Possible = ((move.start_Row + move.end_Row)//2, move.start_Col)
        else:
            self.empassant_Possible = ()
        
        if move.is_Castle_Move:
            if move.end_Col - move.start_Col == 2:
                self.board[move.end_Row][move.end_Col-1] = self.board[move.end_Row][move.end_Col+1]
                self.board[move.end_Row][move.end_Col+1] = '--'
            else:
                self.board[move.end_Row][move.end_Col+1] = self.board[move.end_Row][move.end_Col-2]
                self.board[move.end_Row][move.end_Col-2] = '--'

        self.update_Castle_Right(move)
        self.castle_Right_Log.append(Castle_Rights(self.current_Castling_Right.wks, self.current_Castling_Right.bks,
                                                   self.current_Castling_Right.wqs, self.current_Castling_Right.bqs))
        
     
    def re_Move(self):
        if len(self.move_Log) != 0:
            move = self.move_Log.pop()
            self.board[move.start_Row][move.start_Col] = move.piece_Moved
            self.board[move.end_Row][move.end_Col] = move.piece_Captured
            self.White_To_Move = not self.White_To_Move
            
            if move.piece_Moved == 'wK':
                self.While_King_Location = (move.start_Row,move.start_Col)
            elif move.piece_Moved == 'bK':
                self.Black_King_Location = (move.start_Row,move.start_Col)
                
            if move.is_Empasssant_Move:
                self.board[move.end_Row][move.end_Col] = '--'
                self.board[move.start_Row][move.end_Col] = move.piece_Captured
                self.empassant_Possible = (move.end_Row, move.end_Col)
            
            if move.piece_Moved[1] == 'p' and abs(move.start_Row - move.end_Row) == 2:
                self.empassant_Possible = ()
            
            self.castle_Right_Log.pop()
            self.current_Castling_Right = self.castle_Right_Log[-1]
            
            if move.is_Castle_Move:
                if move.end_Col - move.start_Col == 2:
                   self.board[move.end_Row][move.end_Col+1] = self.board[move.end_Row][move.end_Col-1]
                   self.board[move.end_Row][move.end_Col-1] = '--' 
                else:
                   self.board[move.end_Row][move.end_Col-2] = self.board[move.end_Row][move.end_Col+1]
                   self.board[move.end_Row][move.end_Col+1] = '--' 
                   
            self.CHECKMATE = False
            self.DRAW = False 


    def get_Valid_Moves(self):
        
        temp_Empassant_Possible = self.empassant_Possible
        temp_Castle_Right = Castle_Rights(self.current_Castling_Right.wks, self.current_Castling_Right.bks,
                                           self.current_Castling_Right.wqs, self.current_Castling_Right.bqs)     

        moves = []
        self.in_Check, self.pins, self.checks = self.check_For_Pins_and_Checks()
        if self.White_To_Move:
            king_Row = self.While_King_Location[0]
            king_Col = self.While_King_Location[1]
        else:
            king_Row = self.Black_King_Location[0]
            king_Col = self.Black_King_Location[1]
        self.get_Castle_Moves(king_Row,king_Col,moves)
        if self.in_Check:
            if len(self.checks) == 1:
                moves = self.get_All_Possible_Moves()
                check = self.checks[0]
                check_Row = check[0]
                check_Col = check[1]
                piece_Checking = self.board[check_Row][check_Col]
                valid_SQs = []
                if piece_Checking[1] == 'N':
                    valid_SQs = [(check_Row,check_Col)]
                else:
                    for i in range(1, 8):
                        valid_SQ = (king_Row + check[2] * i, king_Col + check[3] * i) 
                        valid_SQs.append(valid_SQ)
                        if valid_SQ[0] == check_Row and valid_SQ[1] == check_Col:
                            break
                    
                for i in range(len(moves)-1,-1,-1):
                    if moves[i].piece_Moved[1] != 'K':
                        if not (moves[i].end_Row, moves[i].end_Col) in valid_SQs:
                            moves.remove(moves[i])
            else:
                self.get_King_Moves(king_Row, king_Col, moves)
        else:
            moves = self.get_All_Possible_Moves()

        self.empassant_Possible = temp_Empassant_Possible        
        self.current_Castling_Right = temp_Castle_Right
        return moves
 
    #==========================================================================================

    def update_Castle_Right(self, move):
        if move.piece_Moved == 'wK':
            self.current_Castling_Right.wks = False
            self.current_Castling_Right.wqs = False
        elif move.piece_Moved == 'bK':
            self.current_Castling_Right.bks = False
            self.current_Castling_Right.bqs = False
        if move.piece_Moved == 'wR':
            if move.start_Row == 7:
                if move.start_Col == 0:
                    self.current_Castling_Right.wqs = False
                elif move.start_Col == 7:
                    self.current_Castling_Right.wks = False
        if move.piece_Moved == 'bR':
            if move.start_Row == 0:
                if move.start_Col == 0:
                    self.current_Castling_Right.bqs = False
                elif move.start_Col == 7:
                    self.current_Castling_Right.bks = False
    
    def get_Castle_Moves(self, row, col, moves):
        in_Check, pins, checks = self.check_For_Pins_and_Checks()
        if self.in_Check:
            return
        if (self.White_To_Move and self.current_Castling_Right.wks) or (not self.White_To_Move and self.current_Castling_Right.bks) :
            self.get_KingSide_Castle_Moves(row, col, moves, checks)
        if (self.White_To_Move and self.current_Castling_Right.wqs) or (not self.White_To_Move and self.current_Castling_Right.bqs) :
            self.get_QueenSide_Castle_Moves( row, col, moves, checks)

    def get_KingSide_Castle_Moves(self, row, col, moves, checks):
        if self.board[row][col+1] == '--' and self.board[row][col+2] == '--':
            if (row,col+2) not in checks:
                moves.append(Move((row,col),(row,col+2),self.board, is_Castle_Move=True))

    def get_QueenSide_Castle_Moves(self, row, col, moves, checks):
        if self.board[row][col-1] == '--' and self.board[row][col-2] and self.board[row][col-3] == '--':
            if (row,col-2) not in checks:
                moves.append(Move((row,col),(row,col-2),self.board, is_Castle_Move=True))

    #==========================================================================================

    def check_For_Pins_and_Checks(self):
        pins = []
        checks = []
        in_Check = False
        if self.White_To_Move:
            enemy = 'b'
            ally = 'w'
            start_Row = self.While_King_Location[0]
            start_Col = self.While_King_Location[1]
        else:
            enemy = 'w'
            ally = 'b'
            start_Row = self.Black_King_Location[0]
            start_Col = self.Black_King_Location[1]
        
        directions = ((-1,0), (0,-1), (1,0), (0,1), (-1,-1), (1,1), (-1,1), (1,-1))
        for j in range(len(directions)):
            d = directions[j] 
            possible_Pin = ()
            for i in range(1,8):
                end_Row = start_Row + d[0] * i
                end_Col = start_Col + d[1] * i 
                if 0 <= end_Row < 8 and 0<= end_Col < 8:
                    end_Piece = self.board[end_Row][end_Col]
                    if end_Piece[0] == ally and end_Piece[1] != 'K':
                        if possible_Pin == ():
                            possible_Pin = (end_Row, end_Col, d[0], d[1])
                        else:
                            break
                    elif end_Piece[0] == enemy:
                        type = end_Piece[1]
                    
                        if (0 <= j <= 3 and type == 'R') or \
                            (4 <= j <= 7 and type == 'B') or \
                            (i == 1 and type == 'p' and ((enemy == 'w' and 6 <= j <= 7) or (enemy == 'b' and 4 <= j <= 5))) or \
                            (type == 'Q') or (i == 1 and type == 'K'):
                            if possible_Pin == ():
                                in_Check =  True
                                checks.append((end_Row, end_Col, d[0], d[1]))
                                break
                            else:
                                pins.append(possible_Pin)
                                break
                        else:
                            break
                else:
                    break
        knight_moves = ((-2,-1),(-2,1),(-1,-2),(-1,2),(1,-2),(1,2),(2,-1),(2,1))
        for m in knight_moves:
            end_Row = start_Row + m[0]
            end_Col = start_Col + m[1]
            if 0 <= end_Row < 8 and 0<= end_Col < 8:
                end_Piece = self.board[end_Row][end_Col]
                if end_Piece[0] == enemy and end_Piece[1] == 'N':
                     in_Check =  True
                     checks.append((end_Row, end_Col, m[0], m[1]))
                
        return in_Check, pins, checks

    def is_Checkmated(self):
        in_Check, pins, checks = self.check_For_Pins_and_Checks()
        if not in_Check:
            return

        valid_moves = self.get_Valid_Moves()
        if len(valid_moves) == 0:
            self.CHECKMATE = True 
            return

        for move in valid_moves:
            if move.piece_Moved[1] == 'K': 
                return  

        self.CHECKMATE = True 

    
    def is_DRAW(self):
        if not self.in_Check:
            valid_moves = self.get_Valid_Moves()
            if len(valid_moves) == 0:
                self.DRAW = True
                return

        if len(self.move_Log) >= 100:
            for move in self.move_Log[-100:]:
                if move.piece_Captured != '--' or move.piece_Moved[1] == 'p':
                    return
            self.DRAW = True
            return


    #==========================================================================================

    def get_All_Possible_Moves(self):
        moves = []
        for row in range(len(self.board)):
            for col in range(len(self.board[row])):
                turn = self.board[row][col][0]
                if (turn == 'w' and self.White_To_Move) or (turn == 'b' and not self.White_To_Move):
                    piece = self.board[row][col][1]
                    self.move_Functions[piece](row, col, moves)
                    '''
                    if piece == 'p':
                        self.get_Pawn_Moves(row,col,moves)
                    elif piece == 'R':
                        self.get_Rook_Moves(row,col,moves)
                    elif piece == 'K':
                        self.get_King_Moves(row,col,moves)
                    elif piece == 'N':
                        self.get_Knight_Moves(row,col,moves)
                    elif piece == 'B':
                        self.get_Bishop_Moves(row,col,moves)
                    elif piece == 'Q':
                        self.get_Queen_Moves(row,col,moves)
                    '''              
        return moves
    
    #============================================================================================
    
    def get_Pawn_Moves(self, row, col, moves):
        pieces_Pinned = False
        pin_Direction = ()
        for i in range(len(self.pins)-1,-1,-1):
            if self.pins[i][0] == row and self.pins[i][1] == col:
                pieces_Pinned = True                
                pin_Direction = (self.pins[i][2], self.pins[i][3])
                self.pins.remove(self.pins[i])
                break

        if self.White_To_Move:
            if self.board[row - 1][col] == "--":
                if not pieces_Pinned or pin_Direction == (-1, 0):
                    moves.append(Move((row, col),(row-1,col),self.board))
                    if row == 6 and self.board[row-2][col] == '--':
                        moves.append(Move((row, col),(row-2, col),self.board))
                        
            if col-1 >= 0:
                if self.board[row-1][col-1][0]=='b':
                    if not pieces_Pinned or pin_Direction == (-1, -1):
                        moves.append(Move((row, col),(row-1, col-1),self.board))   
                elif (row -1, col-1) == self.empassant_Possible:
                    if not pieces_Pinned or pin_Direction == (-1, -1):
                        moves.append(Move((row, col),(row-1, col-1),self.board, is_Empasssant_Move= True))                     
            if col+1 <= 7:
                if self.board[row-1][col+1][0]=='b':
                    if not pieces_Pinned or pin_Direction == (-1, 1):
                        moves.append(Move((row, col),(row-1, col+1),self.board)) 
                elif (row -1, col+1) == self.empassant_Possible:
                    if not pieces_Pinned or pin_Direction == (-1, 1):
                        moves.append(Move((row, col),(row-1, col+1),self.board, is_Empasssant_Move= True)) 
        else:
            if self.board[row + 1][col] == "--":
                if not pieces_Pinned or pin_Direction == (1, 0):
                    moves.append(Move((row, col),(row+1,col),self.board))
                    if row == 1 and self.board[row+2][col] == '--':
                        moves.append(Move((row, col),(row+2, col),self.board))
                        
            if col-1 >= 0:
                if self.board[row+1][col-1][0]=='w':
                    if not pieces_Pinned or pin_Direction == (+1, -1):
                        moves.append(Move((row, col),(row+1, col-1),self.board)) 
                elif (row+1, col-1) == self.empassant_Possible:
                    if not pieces_Pinned or pin_Direction == (1, -1):
                        moves.append(Move((row, col),(row+1, col-1),self.board, is_Empasssant_Move= True))     
            if col+1 <= 7: 
                if self.board[row+1][col+1][0]=='w':
                    if not pieces_Pinned or pin_Direction == (1, 1):
                        moves.append(Move((row, col),(row+1, col+1),self.board)) 
                elif (row +1, col+1) == self.empassant_Possible:
                    if not pieces_Pinned or pin_Direction == (1, 1):
                        moves.append(Move((row, col),(row+1, col+1),self.board, is_Empasssant_Move= True)) 
                    
    def get_Rook_Moves(self,row,col,moves):
        pieces_Pinned = False
        pin_Direction = ()
        for i in range(len(self.pins)-1,-1,-1):
            if self.pins[i][0] == row and self.pins[i][1] == col:
                pieces_Pinned = True                
                pin_Direction = (self.pins[i][2], self.pins[i][3])
                if self.board[row][col][1] != "Q":
                    self.pins.remove(self.pins[i])
                break       

        directions = ((-1,0),(0,-1),(1,0),(0,1))
        enemy_Color = 'b' if self.White_To_Move else "w"
        for direct in directions:
            for i in range(1,8):
                end_Rows = row + direct[0] * i
                end_Cols = col + direct[1] * i
                if 0 <= end_Rows < 8 and 0 <= end_Cols < 8:
                    if not pieces_Pinned or pin_Direction == direct or pin_Direction == (-direct[0],-direct[1]):
                        end_Piece = self.board[end_Rows][end_Cols]
                        if end_Piece == "--":
                            moves.append(Move((row,col),(end_Rows,end_Cols),self.board))
                        elif end_Piece[0] == enemy_Color:
                            moves.append(Move((row,col),(end_Rows,end_Cols),self.board))
                            break
                        else:
                            break
                    else:
                        break

    def get_King_Moves(self,row,col,moves):
        row_Moves = (-1, -1, -1,  0, 0,  1, 1, 1)
        col_Moves = (-1,  0,  1, -1, 1, -1, 0, 1)
        team_Color = "w" if self.White_To_Move else "b"
        for i in range(8):
            end_Rows = row + row_Moves[i]
            end_Cols = col + col_Moves[i]
            if 0 <= end_Rows < 8 and 0 <= end_Cols < 8:
                end_Piece = self.board[end_Rows][end_Cols]  
                if end_Piece[0] != team_Color:
                    if team_Color == 'w':
                        self.While_King_Location = (end_Rows,end_Cols)
                    else:
                        self.Black_King_Location = (end_Rows,end_Cols)
                        
                    in_Check, pins, checks = self.check_For_Pins_and_Checks()
                    if not in_Check:
                        moves.append(Move((row,col),(end_Rows,end_Cols),self.board))
                    if team_Color == 'w':
                        self.While_King_Location = (row,col)
                    else:
                        self.Black_King_Location = (row,col)
                        
        self.get_Castle_Moves(row, col, moves)

    def get_Queen_Moves(self,row,col,moves):
        self.get_Rook_Moves(row,col,moves)
        self.get_Bishop_Moves(row,col,moves)
    
    def get_Bishop_Moves(self,row,col,moves):
        pieces_Pinned = False
        pin_Direction = ()
        for i in range(len(self.pins)-1,-1,-1):
            if self.pins[i][0] == row and self.pins[i][1] == col:
                pieces_Pinned = True                
                pin_Direction = (self.pins[i][2], self.pins[i][3])
                self.pins.remove(self.pins[i])
                break
            
        directions = ((-1,-1),(-1,1),(1,-1),(1,1))
        enemy_Color = 'b' if self.White_To_Move else "w"
        for direct in directions:
            for i in range(1,8):
                end_Rows = row + direct[0] * i
                end_Cols = col + direct[1] * i
                if 0 <= end_Rows < 8 and 0 <= end_Cols < 8:
                    if not pieces_Pinned or pin_Direction == direct or pin_Direction == (-direct[0],-direct[1]):
                        end_Piece = self.board[end_Rows][end_Cols]
                        if end_Piece == "--":
                            moves.append(Move((row,col),(end_Rows,end_Cols),self.board))
                        elif end_Piece[0] == enemy_Color:
                            moves.append(Move((row,col),(end_Rows,end_Cols),self.board))
                            break
                        else:
                            break
                    else:
                        break

    def get_Knight_Moves(self,row,col,moves):
        pieces_Pinned = False
        for i in range(len(self.pins)-1,-1,-1):
            if self.pins[i][0] == row and self.pins[i][1] == col:
                pieces_Pinned = True                
                self.pins.remove(self.pins[i])
                break

        knight_moves = ((-2,-1),(-2,1),(-1,-2),(-1,2),(1,-2),(1,2),(2,-1),(2,1))
        team_Color = "w" if self.White_To_Move else "b"
        for mov in knight_moves:
            end_Rows = row + mov[0]
            end_Cols = col + mov[1]
            if 0 <= end_Rows < 8 and 0 <= end_Cols < 8:
                if not pieces_Pinned:
                    end_Piece = self.board[end_Rows][end_Cols]  
                    if end_Piece[0] != team_Color:
                        moves.append(Move((row,col),(end_Rows,end_Cols),self.board))


#========================================================================================================
#========================================================================================================
class Move():
    
    ranks_To_Rows = {"1": 7, "2": 6, "3": 5, "4": 4,
                     "5": 3, "6": 2, "7": 1, "8": 0}
    rows_To_Ranks = {v: k for k, v in ranks_To_Rows.items()}
    files_To_Cols = {"a": 0, "b": 1, "c": 2, "d": 3,
                     "e": 4, "f": 5, "g": 6, "h": 7}
    cols_To_Files = {v: k for k, v in files_To_Cols.items()}

    def __init__(self, start_SQ, end_SQ, board, is_Empasssant_Move = False, is_Castle_Move=False):
        self.start_Row = start_SQ[0]
        self.start_Col = start_SQ[1]
        self.start_Col = start_SQ[1]
        self.end_Row = end_SQ[0]
        self.end_Col = end_SQ[1]
        self.piece_Moved = board[self.start_Row][self.start_Col]
        self.piece_Captured = board[self.end_Row][self.end_Col]
        
        self.is_Empasssant_Move = is_Empasssant_Move
        if self.is_Empasssant_Move:
            self.piece_Captured = 'wp' if self.piece_Moved == 'bp' else 'bp'

        self.is_Pawn_Promotion = (self.piece_Moved == 'wp' and self.end_Row == 0) or (self.piece_Moved == 'bp' and self.end_Row == 7)
        
        self.is_Castle_Move = is_Castle_Move

        self.move_ID = self.start_Row * 1000 + self.start_Col * 100 + self.end_Row * 10 + self.end_Col
        
    def __eq__(self, other):
        if isinstance(other, Move):
           return self.move_ID == other.move_ID
        return False

    def get_Chess_Notation(self):
        return self.get_Rank_File(self.start_Row, self.start_Col) + self.get_Rank_File(self.end_Row, self.end_Col)
    
    def get_Rank_File(self, row, col):
        return self.cols_To_Files[col] + self.rows_To_Ranks[row]
    
#==========================================================================================================
#==========================================================================================================
class Castle_Rights():
    def __init__(self, wks, bks, wqs, bqs):
        
        self.bks = bks
        self.wks = wks
        self.bqs = bqs
        self.wqs = wqs


#==========================================================================================================
#==========================================================================================================