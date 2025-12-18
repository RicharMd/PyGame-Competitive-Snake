import random
import sys
import tkinter as tk
from Setting import Setting
import Apple
def update_snack(root,map,frame2):
    if(not Setting.is_game_over):
        getApple()
        isEatAplle(Setting.snack_location)
        update_movement(map,1)
        if(Setting.game_players==2):
            isCollision(map,frame2,root)
        isHitSnackBody(map, frame2,root,Setting.snack_location)
        ifOverEdge(map,root,frame2)

    root.after(Setting.game_fame,update_snack,root,map,frame2)

def update_snack2(root,map,frame2):
    if (not Setting.is_game_over and Setting.game_players==2):
        getApple()
        isEatAplle(Setting.snack2_location)
        update_movement(map,2)
        isCollision(map,frame2,root)
        isHitSnackBody(map, frame2,root,Setting.snack_location)
        ifOverEdge(map,root,frame2)
    root.after(Setting.game_fame2, update_snack2, root, map,frame2)


def key_board_event(event):
    #for player 1
    if(event.type==tk.EventType.KeyPress):
        if(event.keysym=="Up"):
            if(Setting.snack_direction!=2):
                Setting.snack_direction=1
        elif (event.keysym == "Down"):
            if (Setting.snack_direction != 1):
                Setting.snack_direction = 2
        elif (event.keysym == "Left"):
            if (Setting.snack_direction != 4):
                Setting.snack_direction = 3
        elif (event.keysym == "Right"):
            if (Setting.snack_direction != 3):
                Setting.snack_direction = 4
        elif (event.keysym == "space"):
            Setting.game_fame = 30


        #for player 2
        if (event.keysym == "w" or event.keysym == "W" ):
            if (Setting.snack2_direction != 2):
                Setting.snack2_direction = 1
        elif (event.keysym == "s" or event.keysym == "S"):
            if (Setting.snack2_direction != 1):
                Setting.snack2_direction = 2
        elif (event.keysym == "A" or event.keysym == "a"):
            if (Setting.snack2_direction != 4):
                Setting.snack2_direction = 3
        elif (event.keysym == "D" or event.keysym == "d"):
            if (Setting.snack2_direction != 3):
                Setting.snack2_direction = 4
        elif (event.keysym == "Shift_L" or event.keysym == "Shift_R" ):
            Setting.game_fame2 = 30

    if (event.type == tk.EventType.KeyRelease):
        # print(1)
        if (event.keysym == "space") :
            Setting.game_fame=60

        if (event.keysym == "Shift_L" or event.keysym == "Shift_R" ):
            Setting.game_fame2=60




def bind_event(root):
    root.bind("<KeyPress>",key_board_event)
    root.bind("<KeyRelease>",key_board_event)

def update_movement(map,i):
    # print(Setting.snack_location)
    # for snack1
    if(i==1):

        snack_head_loc = Setting.snack_location[len(Setting.snack_location) - 1]
        if (Setting.snack_direction == 1):
            new_snack_head_loc = (snack_head_loc[0], snack_head_loc[1] - (Setting.snack_speed))
        elif (Setting.snack_direction == 2):
            new_snack_head_loc = (snack_head_loc[0], snack_head_loc[1] + (Setting.snack_speed))

        elif (Setting.snack_direction == 3):
            new_snack_head_loc = (snack_head_loc[0] - (Setting.snack_speed), snack_head_loc[1])

        elif (Setting.snack_direction == 4):
            new_snack_head_loc = (snack_head_loc[0] + (Setting.snack_speed), snack_head_loc[1])

        Setting.snack_location.append(new_snack_head_loc)
        Setting.snack_location.pop(0)


    #for snack2
    if(i==2):
        snack2_head_loc = Setting.snack2_location[len(Setting.snack2_location) - 1]
        if (Setting.snack2_direction == 1):
            new_snack2_head_loc = (snack2_head_loc[0], snack2_head_loc[1] - (Setting.snack_speed))
        elif (Setting.snack2_direction == 2):
            new_snack2_head_loc = (snack2_head_loc[0], snack2_head_loc[1] + (Setting.snack_speed))

        elif (Setting.snack2_direction == 3):
            new_snack2_head_loc = (snack2_head_loc[0] - (Setting.snack_speed), snack2_head_loc[1])

        elif (Setting.snack2_direction == 4):
            new_snack2_head_loc = (snack2_head_loc[0] + (Setting.snack_speed), snack2_head_loc[1])

        Setting.snack2_location.append(new_snack2_head_loc)
        Setting.snack2_location.pop(0)
    map.draw()

def ifOverEdge(map,root,frame2):
    snack_head_loc=Setting.snack_location[len(Setting.snack_location)-1]
    snack2_head_loc=Setting.snack2_location[len(Setting.snack2_location)-1]

    if(snack_head_loc[0]>790 or snack_head_loc[0]<0 or snack_head_loc[1]<0 or snack_head_loc[1]>790 or snack2_head_loc[0]>790 or snack2_head_loc[0]<0 or snack2_head_loc[1]<0 or snack2_head_loc[1]>790):
        if(Setting.game_mode==1):
            print("dead in overedge")
        #一些相关的碰到墙后的处理，在这里先把处理定为重新新游戏
            Setting.is_game_over=True
            if(snack2_head_loc[0]>790 or snack2_head_loc[0]<0 or snack2_head_loc[1]<0 or snack2_head_loc[1]>790):
                Setting.who_win=1
            else:
                Setting.who_win=2
            afterGameOver(frame2,map,root)
                # reNewGame(map)
        # 这里像下面这么直接在列表的原指针（地址）【感觉不太准确】改变每个位置赋值好像地址不会变，
        # 但是假如像上面那样直接等于一个新的列表，貌似指针和地址就改变了，为了方便还是采取上面那种

        # Setting.snack_location[0]=(400,390)
        # Setting.snack_location[1]=(400,380)
        # Setting.snack_location[2]=(400,370)
        elif(Setting.game_mode==2):
            if(snack_head_loc[0]>790):
                Setting.snack_location[len(Setting.snack_location)-1]=(0,Setting.snack_location[len(Setting.snack_location)-1][1])
            elif(snack_head_loc[0]<0):
                Setting.snack_location[len(Setting.snack_location)-1]=(790,Setting.snack_location[len(Setting.snack_location)-1][1])
            elif(snack_head_loc[1]<0):
                Setting.snack_location[len(Setting.snack_location)-1]=(Setting.snack_location[len(Setting.snack_location)-1][0],790)
            elif(snack_head_loc[1]>790):
                Setting.snack_location[len(Setting.snack_location)-1]=(Setting.snack_location[len(Setting.snack_location)-1][0],0)

            if (snack2_head_loc[0] > 790):
                Setting.snack2_location[len(Setting.snack2_location) - 1] = (0, Setting.snack2_location[len(Setting.snack2_location) - 1][1])
            elif (snack2_head_loc[0] < 0):
                Setting.snack2_location[len(Setting.snack2_location) - 1] = (790, Setting.snack2_location[len(Setting.snack2_location) - 1][1])
            elif (snack2_head_loc[1] < 0):
                Setting.snack2_location[len(Setting.snack2_location) - 1] = (Setting.snack2_location[len(Setting.snack2_location) - 1][0], 790)
            elif (snack2_head_loc[1] > 790):
                Setting.snack2_location[len(Setting.snack2_location) - 1] = (Setting.snack2_location[len(Setting.snack2_location) - 1][0], 0)





def reNewGame(current_frame,map):
    Setting.snack_location = [(400, 390), (400, 380), (400, 370)]
    Setting.snack2_location = [(10, 780), (10,770),(10,760)]

    Apple.apple_list=[]
    Setting.is_game_over=False
    Apple.apple_num=1
    Setting.snack_direction = 1
    Setting.snack2_direction=1
    Setting.snack_speed = 10
    Setting.snack1_score[0]=0
    map.draw()
    switchFrame(current_frame,map)

def isRectangleInterset(x11,y11,x12,y12,x21,y21,x22,y22):
    if(x11>=x22 or x12<=x21 or y11>=y22 or y12<=y21):
        return False
    else:
        return True

def getApple():
    if(len(Apple.apple_list)==0):
        for i in range(0,Apple.apple_num):
            Apple.apple_list.append((random.randint(0,790),random.randint(0,790)))
        if(Apple.apple_num<19):
            Apple.apple_num+=1
def afterEatApple(i,snack):
    Apple.apple_list.pop(i)
    snack_head_loc = snack[len(snack) - 1]
    if(snack==Setting.snack_location):
        if (Setting.snack_direction == 1):
            new_snack_head_loc = (snack_head_loc[0], snack_head_loc[1] - (Setting.snack_speed))
        elif (Setting.snack_direction == 2):
            new_snack_head_loc = (snack_head_loc[0], snack_head_loc[1] + (Setting.snack_speed))

        elif (Setting.snack_direction == 3):
            new_snack_head_loc = (snack_head_loc[0] - (Setting.snack_speed), snack_head_loc[1])

        elif (Setting.snack_direction == 4):
            new_snack_head_loc = (snack_head_loc[0] + (Setting.snack_speed), snack_head_loc[1])

        Setting.snack1_score[0]+=1
        if(Setting.snack1_score[1]<Setting.snack1_score[0]):
            Setting.snack1_score[1]=Setting.snack1_score[0]
        Setting.highest_score.set(str(Setting.snack1_score[1]))
        Setting.current_score.set(str(Setting.snack1_score[0]))


    if (snack == Setting.snack2_location):
        if (Setting.snack2_direction == 1):
            new_snack_head_loc = (snack_head_loc[0], snack_head_loc[1] - (Setting.snack_speed))
        elif (Setting.snack2_direction == 2):
            new_snack_head_loc = (snack_head_loc[0], snack_head_loc[1] + (Setting.snack_speed))

        elif (Setting.snack2_direction == 3):
            new_snack_head_loc = (snack_head_loc[0] - (Setting.snack_speed), snack_head_loc[1])

        elif (Setting.snack2_direction == 4):
            new_snack_head_loc = (snack_head_loc[0] + (Setting.snack_speed), snack_head_loc[1])

        Setting.snack2_score[0] += 1
        if (Setting.snack2_score[1] < Setting.snack2_score[0]):
            Setting.snack2_score[1] = Setting.snack2_score[0]


    snack.append(new_snack_head_loc)


def isEatAplle(snack):
    for i in range(0,len(Apple.apple_list)):
        headnum=len(snack)-1
        x11=Apple.apple_list[i][0]
        y11 = Apple.apple_list[i][1]
        x12=Apple.apple_list[i][0]+Apple.apple_size
        y12=Apple.apple_list[i][1]+Apple.apple_size
        x21=snack[headnum][0]
        y21=snack[headnum][1]
        x22=snack[headnum][0]+Setting.snack_rect_width
        y22=snack[headnum][1]+Setting.snack_rect_width
        if(isRectangleInterset(x11,y11,x12,y12,x21,y21,x22,y22)):
            afterEatApple(i,snack)
            return


def isHitSnackBody(map,frame2,root,snack):
    for i in range(0,len(snack)-1):
        headnum = len(snack) - 1
        x11,y11 = snack[i]
        x12 = x11 + Setting.snack_rect_width
        y12 = y11 + Setting.snack_rect_width
        x21,y21 = snack[headnum]
        x22 = x21 + Setting.snack_rect_width
        y22 = y21 + Setting.snack_rect_width
        if (isRectangleInterset(x11, y11, x12, y12, x21, y21, x22, y22)):
            print("dead in hitbody")
            if(snack==Setting.snack_location):
                Setting.who_win=2
                print(2)
            else:
                print(1)
                Setting.who_win=1
            afterHitSnackBody(i,frame2,map,root)
            return

def afterHitSnackBody(i,frame2,map,root):
    Setting.is_game_over = True
    afterGameOver(frame2,map,root)

def handleFrame1(frame1,frame2):
    #game name
    gameTitle=tk.Label(frame1,text="Hungry Snack",font=("Ink Free",80),fg="purple",bg=frame1.cget("bg"))
    gameTitle.pack()
    #my name
    createrName=tk.Label(frame1,text="@Richard.M",font=("Ink Free",40),fg="white",bg=frame1.cget("bg"))
    createrName.pack()
    #some button
    start_button=tk.Button(frame1,text="Start",command=lambda: handleStartButton(frame1,frame2),bg="black",font=("Ink Free",20),fg="purple")
    start_button.pack()
    exit_button=tk.Button(frame1, text="Exit", command=sys.exit, bg="black", font=("Ink Free",20), fg="purple")
    exit_button.pack()


    start_button.place(x=240,y=450)
    exit_button.place(x=240,y=530)
    start_button.config(width=20,height=1)
    exit_button.config(width=20,height=1)

    createrName.place(x=100,y=240)
    gameTitle.place(x=100,y=100)

def handleStartButton(frame1,frame2):
        frame1.pack_forget()
        frame2.pack()
def handleFrame2(frame2,map):
    #choose bg color
    bgc=tk.Frame(frame2,bg=frame2.cget("bg"),width=150,height= 150,relief=tk.RAISED,borderwidth=5)
    bgc.pack(padx=10,pady=10)
    bgc.place(x=10,y=10)
    Bgc=tk.Label(bgc,text="Choose A Background Color",font=("Ink Free",20),bg="grey",fg="black")
    var1=tk.BooleanVar()
    var2=tk.BooleanVar()
    var3=tk.BooleanVar()
    var4=tk.BooleanVar()
    color1=tk.Checkbutton(bgc,text="   ",bg="#88ADA6",font=("Ink Free",20),anchor=tk.W,command=lambda:handleBgcButton(frame2,map,color1,var1,var2,var3,var4),variable=var1)
    color2=tk.Checkbutton(bgc,text="   ",bg="#CCA4E3",font=("Ink Free",20),anchor=tk.W,command=lambda:handleBgcButton(frame2,map,color2,var2,var1,var3,var4),variable=var2)
    color3=tk.Checkbutton(bgc,text="   ",bg="#4B5CC4",font=("Ink Free",20),anchor=tk.W,command=lambda:handleBgcButton(frame2,map,color3,var3,var1,var2,var4),variable=var3)
    color4=tk.Checkbutton(bgc,text="   ",bg="#EEDEB0",font=("Ink Free",20),anchor=tk.W,command=lambda:handleBgcButton(frame2,map,color4,var4,var1,var2,var3),variable=var4)
    Bgc.grid(row=0,column=0,sticky=tk.NSEW)
    color1.grid(row=1,column=0,sticky=tk.NSEW)
    color2.grid(row=2,column=0,sticky=tk.NSEW)
    color3.grid(row=3,column=0,sticky=tk.NSEW)
    color4.grid(row=4,column=0,sticky=tk.NSEW)

    #choose snake color
    snack_color=tk.Frame(frame2,bg=frame2.cget("bg"),width=150,height= 150,relief=tk.RAISED,borderwidth=5)
    snack_color.pack()
    snack_color.place(x=400,y=10)
    S_c=tk.Label(snack_color,text="Choose A Snack Color",font=("Ink Free",20),bg="grey",fg="black")
    Svar1 = tk.BooleanVar()
    Svar2 = tk.BooleanVar()
    Svar3 = tk.BooleanVar()
    Svar4 = tk.BooleanVar()

    canvas = tk.Canvas(snack_color,height=20,bg="grey")
    canvas.create_rectangle(170, 5, 180, 15, fill=Setting.snack_color)
    canvas.create_rectangle(180, 5, 190, 15, fill=Setting.snack_color)
    canvas.create_rectangle(190,5, 200, 15, fill=Setting.snack_color)
    canvas.grid(row=5, column=0,sticky=tk.NSEW)
    scolor1 = tk.Checkbutton(snack_color, text="   ", bg="#FF2D51", font=("Ink Free", 20), anchor=tk.W,command=lambda: handleScButton(frame2, map, scolor1, Svar1,canvas,Svar2,Svar3,Svar4), variable=Svar1)

    scolor2 = tk.Checkbutton(snack_color, text="   ", bg="#44CEF6", font=("Ink Free", 20), anchor=tk.W, command=lambda: handleScButton(frame2, map, scolor2, Svar2,canvas, Svar1,Svar3,Svar4), variable=Svar2)

    scolor3 = tk.Checkbutton(snack_color, text="   ", bg="#8D4BBB", font=("Ink Free", 20), anchor=tk.W, command=lambda: handleScButton(frame2, map, scolor3, Svar3,canvas, Svar1, Svar2,Svar4), variable=Svar3)

    scolor4 = tk.Checkbutton(snack_color, text="   ", bg="#3DE1AD", font=("Ink Free", 20), anchor=tk.W, command=lambda: handleScButton(frame2, map, scolor4, Svar4,canvas, Svar1,Svar2,Svar3), variable=Svar4)

    S_c.grid(row=0, column=0, sticky=tk.NSEW)
    scolor1.grid(row=1, column=0, sticky=tk.NSEW)
    scolor2.grid(row=2, column=0, sticky=tk.NSEW)
    scolor3.grid(row=3, column=0, sticky=tk.NSEW)
    scolor4.grid(row=4, column=0, sticky=tk.NSEW)


    #player num and game mode choose
    v1 = tk.BooleanVar()
    v2 = tk.BooleanVar()
    v3 = tk.BooleanVar()
    v4 = tk.BooleanVar()
    game_mode = tk.Frame(frame2,bg="grey",width=150,height= 150,relief=tk.RAISED,borderwidth=5)
    Player_num = tk.Label(game_mode, text="How many players :",font=("Ink Free", 20),fg="black",bg="grey")
    one=tk.Checkbutton(game_mode, text="1",font=("Ink Free", 15),fg="Black",bg="grey", anchor=tk.W,command= lambda: handleGameModeButton(one,v1,v2), variable=v1)
    two=tk.Checkbutton(game_mode, text="2",font=("Ink Free", 15),fg="Black",bg="grey", anchor=tk.W,command= lambda: handleGameModeButton(two,v2,v1), variable=v2)
    mode=tk.Label(game_mode, text="Choose a game mode :",font=("Ink Free", 20),fg="Black",bg="grey")
    g_one=tk.Checkbutton(game_mode, text="With Edge",font=("Ink Free",15),fg="Black",bg="grey", anchor=tk.W,command= lambda: handleGameModeButton(g_one,v3,v4), variable=v3)
    g_two=tk.Checkbutton(game_mode, text="Without Edge",font=("Ink Free",15),fg="Black",bg="grey", anchor=tk.W,command= lambda: handleGameModeButton(g_two,v4,v3), variable=v4)
    Player_num.grid(row=0,column=0,sticky=tk.NSEW)
    one.grid(row=1,column=0,sticky=tk.NSEW)
    two.grid(row=2,column=0,sticky=tk.NSEW)
    mode.grid(row=3,column=0,sticky=tk.NSEW)
    g_one.grid(row=4,column=0,sticky=tk.NSEW)
    g_two.grid(row=5,column=0,sticky=tk.NSEW)
    game_mode.pack()
    game_mode.place(x=10,y=400)

    #Game information
    game_inf= tk.Frame(frame2,bg="grey",width=150,height= 150,relief=tk.RAISED,borderwidth=5)
    inf=tk.Label(game_inf,text="Game Opreation:\nPlayer 1:\n 'UP' 'DOWN' 'LEFT' 'RIGHT'\n 'Space' For speed up\n\n Player 2:\n 'W' 'S' 'A' 'D'\n 'SHIFT' For speed up",font=("Ink Free",20),fg="black",bg="grey")
    inf.pack()
    game_inf.pack()
    game_inf.place(x=400,y=400)

    #Start!
    Go=tk.Button(frame2,text="Let's Go!",font=("Ink Free",30),fg="black",bg="#725E82",command=lambda :handleGoButton(frame2,map))
    Go.pack()
    Go.place(x=270,y=700)



def handleBgcButton(frame2,map,color,var,other1,other2,other3):
    if(var.get()):
        frame2.config(bg=color.cget("bg"))
        map.config(bg=color.cget("bg"))
        other1.set(False)
        other2.set(False)
        other3.set(False)


    else:
        frame2.config(bg="#725E82")
        map.config(bg="#FFFFFF")

def handleScButton(frame2,map,color,var,canvas,other1,other2,other3):
    if(var.get()):
        Setting.snack_color =color.cget("bg")
        other1.set(False)
        other2.set(False)
        other3.set(False)
        canvas.delete("all")
        canvas.create_rectangle(170, 5, 180, 15, fill=Setting.snack_color)
        canvas.create_rectangle(180, 5, 190, 15, fill=Setting.snack_color)
        canvas.create_rectangle(190, 5, 200, 15, fill=Setting.snack_color)
        canvas.grid(row=5, column=0, sticky=tk.NSEW)

    else:
        Setting.snack_color ="pink"

def handleSc2Button(color,VAR,Other1,Other2,Other3):
    print(2)
    print(VAR.get())
    if(VAR.get()):
        print(1)
        Setting.snack2_color =color.cget("bg")
        Other1.set(False)
        Other2.set(False)
        Other3.set(False)
    else:
        print(3)
        Setting.snack2_color="black"


def handleGameModeButton(to_check,var,other):
    if(var.get()):
        other.set(False)
        if(to_check.cget("text")=="1"):
            Setting.game_players=1
        if(to_check.cget("text")=="2"):
            Setting.game_players=2
            color=tk.Tk()
            color.geometry("150x130+300+200")
            color.title("Snack2 Color")
            VAR1 = tk.BooleanVar(color)
            VAR2 = tk.BooleanVar(color)
            VAR3 = tk.BooleanVar(color)
            VAR4 = tk.BooleanVar(color)
            snack2_color=tk.Frame(color,bg="grey",width=100,height= 100,relief=tk.RAISED,borderwidth=5)
            snack2_color.pack(fill=tk.BOTH,expand=True)
            scolor1 = tk.Checkbutton(snack2_color, text="   ", bg="#F47983",  anchor=tk.W,command=lambda: handleSc2Button(scolor1,VAR1,VAR2,VAR3,VAR4),variable=VAR1)

            scolor2 = tk.Checkbutton(snack2_color, text="   ", bg="#2EDFA3",  anchor=tk.W,command=lambda: handleSc2Button(scolor2,VAR2,VAR1,VAR3,VAR4),variable=VAR2)

            scolor3 = tk.Checkbutton(snack2_color, text="   ", bg="#FF7500",  anchor=tk.W,command=lambda: handleSc2Button(scolor3,VAR3,VAR1,VAR2,VAR4),variable=VAR3)

            scolor4 = tk.Checkbutton(snack2_color, text="   ", bg="#CCA4E3",  anchor=tk.W,command=lambda: handleSc2Button(scolor4,VAR4,VAR1,VAR2,VAR3),variable=VAR4)
            scolor1.pack(fill=tk.X,expand=True)
            scolor2.pack(fill=tk.X,expand=True)
            scolor3.pack(fill=tk.X,expand=True)
            scolor4.pack(fill=tk.X,expand=True)



        if(to_check.cget("text")=="With Edge"):
            Setting.game_mode=1
        if(to_check.cget("text")=="Without Edge"):
            Setting.game_mode=2
    else:
        Setting.game_mode=1
        Setting.game_players=1
def handleGoButton(frame2,map):
    reNewGame(frame2,map)


def afterGameOver(frame2,map,root):
    end_frame = tk.Frame(root, width=800, height=800, background="#725E82")
    end_frame.pack(fill=tk.BOTH, expand=True)
    map.pack_forget()
    if(Setting.game_players==1):
        Current_score=tk.Label(end_frame,text="Current score: ",font=("Ink Free",25),fg="purple",bg="#725E82")
        Highest_score=tk.Label(end_frame,text="Highest score: ",font=("Ink Free",25),fg="purple",bg="#725E82")
        current_score=tk.Label(end_frame,textvariable=Setting.current_score,font=("Ink Free",20),fg="purple",bg="#725E82")
        highest_score=tk.Label(end_frame,textvariable=Setting.highest_score,font=("Ink Free",20),fg="purple",bg="#725E82")
        current_score.pack()
        highest_score.pack()
        Highest_score.pack()
        Current_score.pack()
        Highest_score.place(x=290,y=100)
        Current_score.place(x=290,y=200)
        current_score.place(x=500,y=100)
        highest_score.place(x=500,y=200)

    elif(Setting.game_players==2):
        if(Setting.who_win==1):
            print(str(1)+"win")
            who_live=tk.Label(end_frame,text="Snack 1 is Alive in the End",font=("Ink Free",30),fg="purple",bg="#725E82")
        else :
            print(str(2)+"win")

            who_live=tk.Label(end_frame,text="Snack 2 is Alive in the End",font=("Ink Free",30),fg="purple",bg="#725E82")
        snack1_score = tk.Label(end_frame, text="Snack 1 Score :"+str(Setting.snack1_score[0]), font=("Ink Free", 25), fg="purple", bg="#725E82")
        snack2_score = tk.Label(end_frame, text="Snack 2 Score :"+str(Setting.snack2_score[0]), font=("Ink Free", 25), fg="purple",bg="#725E82")
        who_live.pack()
        snack1_score.pack()
        snack2_score.pack()
        who_live.place(x=180,y=50)
        snack1_score.place(x=290,y=150)
        snack2_score.place(x=290,y=200)

    Menu = tk.Button(end_frame, text="Menu", font=("Ink Free", 20), fg="purple", bg="black",command=lambda: switchFrame(end_frame, frame2))
    exit = tk.Button(end_frame, text="Exit", font=("Ink Free", 20), fg="purple", bg="black", command=sys.exit)
    new_game = tk.Button(end_frame, text="New Game", font=("Ink Free", 20), fg="purple", bg="black", command=lambda: reNewGame(end_frame, map))
    new_game.pack()
    Menu.pack()
    exit.pack()
    new_game.place(x=250, y=300)
    Menu.place(x=250, y=400)
    exit.place(x=250, y=500)
    Menu.config(width=20, height=1)
    exit.config(width=20, height=1)
    new_game.config(width=20, height=1)
def switchFrame(current_frame,next_frame):
    current_frame.pack_forget()
    next_frame.pack()

def isCollision(map,frame2,root):
    head1=Setting.snack_location[len(Setting.snack_location)-1]
    head2=Setting.snack2_location[len(Setting.snack2_location)-1]
    #detect first snack
    for i in range(0,len(Setting.snack2_location)):
        x11,y11=head1
        x12=x11+Setting.snack_rect_width
        y12=y11+Setting.snack_rect_width
        x21,y21=Setting.snack2_location[i]
        x22=x21+Setting.snack_rect_width
        y22=y21+Setting.snack_rect_width
        if(isRectangleInterset(x11,y11,x12,y12,x21,y21,x22,y22)):
            afterisCollision(map,frame2,root)
            Setting.who_win=1
            return
    #detect the second snack
    for i in range(0,len(Setting.snack_location)):
        x11,y11=head2
        x12=x11+Setting.snack_rect_width
        y12=y11+Setting.snack_rect_width
        x21,y21=Setting.snack_location[i]
        x22=x21+Setting.snack_rect_width
        y22=y21+Setting.snack_rect_width
        if(isRectangleInterset(x11,y11,x12,y12,x21,y21,x22,y22)):
            afterisCollision(map,frame2,root)
            Setting.who_win=1
            return
def afterisCollision(map,frame2,root):
    print("dead in coll")

    Setting.is_game_over = True
    afterGameOver(frame2,map,root)