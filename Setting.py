import tkinter as tk
class Setting:
    snack_location = [(400, 400), (400, 390),(400, 380)]
    snack2_location= [(10, 780), (10,770),(10,760)]
    snack2_color="black"
    highest_score=""
    current_score=""
    snack_direction = 1
    snack2_direction = 1
    snack_speed = 10
    snack_color = "pink"
    player1_lives = 3
    player2_lives = 3
    game_mode = 1
    game_players = 1
    snack1_score = [0,0]   #第一个位置是现在的分数，第二个位置是最高的分数
    snack2_score = [0,0]
    is_game_start = False
    is_game_over = True
    snack_rect_width = 10
    game_fame = 60
    game_fame2=60
    who_win=1
