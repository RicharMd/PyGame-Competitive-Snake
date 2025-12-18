from tkinter import Canvas, Entry
import tkinter as tk
from Setting import Setting
import gameFuction as gf
import Apple
class Maps(Canvas):
    def __init__(self,root,width,height):
        super().__init__(root,width=width,height=height)

    def draw(self):
        self.delete("all")

        # 画果子
        for i in range(0,len(Apple.apple_list)):
            self.create_rectangle(Apple.apple_list[i][0],Apple.apple_list[i][1],Apple.apple_list[i][0]+Apple.apple_size,Apple.apple_list[i][1]+Apple.apple_size,fill=Apple.apple_color)
        #画蛇
        for i in range(0,len(Setting.snack_location)):
            self.create_rectangle(Setting.snack_location[i][0],Setting.snack_location[i][1],Setting.snack_location[i][0]+Setting.snack_rect_width,Setting.snack_location[i][1]+Setting.snack_rect_width,fill=Setting.snack_color)
            # 画蛇2
            if (Setting.game_players == 2):
                # print(3)
                for i in range(0, len(Setting.snack2_location)):
                    self.create_rectangle(Setting.snack2_location[i][0], Setting.snack2_location[i][1],Setting.snack2_location[i][0] + Setting.snack_rect_width,Setting.snack2_location[i][1] + Setting.snack_rect_width,fill=Setting.snack2_color)

        # 计分
            if(Setting.game_players ==1):
                self.create_text(250,20,text="Current Score:"+str(Setting.snack1_score[0]),font=("Ink Free",20),fill="purple")
                self.create_text(490,20,text="Highest Score:"+str(Setting.snack1_score[1]),font=("Ink Free",20),fill="purple")
            else:
                self.create_text(250, 20, text="Snack1 Score:" + str(Setting.snack1_score[0]), font=("Ink Free", 20),fill="purple")
                self.create_text(490, 20, text="Snack2 Score:" + str(Setting.snack2_score[0]), font=("Ink Free", 20),fill="purple")
