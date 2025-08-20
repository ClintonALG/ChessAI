#========================================================================================================
#========================================================================================================

import random
import Chess_Building

#========================================================================================================
#========================================================================================================

piece_Score = {'K' : 0, 'Q' : 9 , 'R' : 5 , 'N' : 3 , 'B' : 3 , 'p' : 1}
CHECKmate = 10000
DRaw = 0
DEPTH = 3 #jump_step

#========================================================================================================

def find_Random_Move(valid_Moves):
    return random.choice(valid_Moves)

def score_Team(board):
    score = 0
    for row in board:
        for sq in row:
            if sq[0] == 'w':
                score += piece_Score[sq[1]]
            elif sq[0] == 'b':
                score -= piece_Score[sq[1]]
                
    return score

def score_Board(gs):
    if gs.CHECKMATE:
        if gs.White_To_Move:
            return -CHECKmate
        else:
            return CHECKmate
    elif gs.DRAW:
        return DRaw

    score = 0
    for row in gs.board:
        for sq in row:
            if sq[0] == 'w':
                score += piece_Score[sq[1]]
            elif sq[0] == 'b':
                score -= piece_Score[sq[1]]

    return score

def find_Best_Move(gs, valid_Moves, lv):
    # Tìm nước đi tốt nhất bằng thuật toán Minimax với cắt tỉa Alpha-Beta
    if(lv == 1):
        next_Move = find_Move_Min_Max_depth1(gs, valid_Moves)
    else:
        _, next_Move = find_Move_Min_Max_Alpha_Beta(gs, valid_Moves, DEPTH, -CHECKmate, CHECKmate)
    if next_Move is None:
        next_Move = find_Random_Move(valid_Moves)  # Nếu không tìm thấy nước đi tốt, chọn ngẫu nhiên
    return next_Move

#================================================================================================================
#MinMax-AlphaBeta

def find_Move_Min_Max_Alpha_Beta(gs, valid_Moves, depth, alpha, beta):
    if depth == 0 or gs.CHECKMATE or gs.DRAW:
        return score_Board(gs), None  # Trả về điểm số của bàn cờ nếu đạt độ sâu tối đa hoặc kết thúc ván cờ

    turn_Multiplier = 1 if gs.White_To_Move else -1  # Xác định lượt đi của người chơi
    best_Score = -CHECKmate
    best_Move = None
    random.shuffle(valid_Moves)  # Trộn ngẫu nhiên các nước đi hợp lệ

    for move in valid_Moves:
        gs.make_Move(move)  # Thực hiện nước đi
        next_Moves = gs.get_Valid_Moves()  # Lấy các nước đi hợp lệ tiếp theo
        score, _ = find_Move_Min_Max_Alpha_Beta(gs, next_Moves, depth - 1, -beta, -alpha)
        score = -score  # Đảo ngược điểm số để tối thiểu hóa điểm số của đối thủ
        gs.re_Move()  # Hoàn tác nước đi

        if score > best_Score:
            best_Score = score
            best_Move = move
        alpha = max(alpha, score)
        if alpha >= beta:
            break  # Cắt tỉa Alpha-Beta

    return best_Score, best_Move

def find_Move_Min_Max_depth1(gs, valid_Moves):
    turn_Multiplier = 1 if gs.White_To_Move else -1
    next_Move = None
    opponent_Min_Max_Score = CHECKmate  
    random.shuffle(valid_Moves)
    for player_Move in valid_Moves:
        gs.make_Move(player_Move)
        oppenent_Move = gs.get_Valid_Moves()
        opponent_Max_Score = -CHECKmate
        for move in oppenent_Move:
            gs.make_Move(move)
            if gs.CHECKMATE:    
                score = -turn_Multiplier * CHECKmate
            elif gs.DRAW:
                score = DRaw
            else:
                score = -turn_Multiplier * score_Team(gs.board)
            if score > opponent_Max_Score:
                opponent_Max_Score = score
            gs.re_Move()
        if opponent_Max_Score < opponent_Min_Max_Score:  
            opponent_Min_Max_Score = opponent_Max_Score 
            next_Move = player_Move
        gs.re_Move()
    return next_Move

# def find_Move_Min_Max_Alpha_Beta(gs, valid_Moves, depth, alpha, beta):
#     if depth == 0 or gs.CHECKMATE or gs.DRAW:
#         return score_Board(gs), None  # Trả về điểm số của bàn cờ nếu đạt độ sâu tối đa hoặc kết thúc ván cờ

#     best_Score = -CHECKmate if gs.White_To_Move else CHECKmate
#     best_Move = None

#     # Duyệt qua tất cả các nước đi hợp lệ
#     for move in valid_Moves:
#         gs.make_Move(move)  # Thực hiện nước đi
#         next_Moves = gs.get_Valid_Moves()  # Lấy các nước đi hợp lệ tiếp theo

#         # Đệ quy để tìm điểm số của các nước đi tiếp theo
#         score, _ = find_Move_Min_Max_Alpha_Beta(gs, next_Moves, depth - 1, -beta, -alpha)

#         # Đảo ngược điểm số để tìm chiến thuật tối ưu cho người chơi (đối thủ)
#         score = -score  

#         gs.re_Move()  # Hoàn tác nước đi

#         # Cập nhật điểm số và nước đi tốt nhất
#         if gs.White_To_Move:  # Nếu là lượt đi của người chơi, tìm tối đa
#             if score > best_Score:
#                 best_Score = score
#                 best_Move = move
#             alpha = max(alpha, score)  # Cập nhật alpha

#             if alpha >= beta:  # Cắt tỉa Alpha-Beta
#                 break
#         else:  # Nếu là lượt đi của đối thủ, tìm tối thiểu
#             if score < best_Score:
#                 best_Score = score
#                 best_Move = move
#             beta = min(beta, score)  # Cập nhật beta

#             if alpha >= beta:  # Cắt tỉa Alpha-Beta
#                 break

#     return best_Score, best_Move


        
        






