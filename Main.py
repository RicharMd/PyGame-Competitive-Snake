import tkinter as tk

from Map import Maps
import gameFuction as gf
from Setting import Setting


#Creat a root
root=tk.Tk()
root.title("Snack")
root.geometry("800x800")
Setting.current_score=tk.StringVar()
Setting.highest_score=tk.StringVar()
Setting.current_score.set("0")
Setting.highest_score.set("0")

#create the some frame

#entery
frame1=tk.Frame(root,width=800,height=800,background="#725E82")
frame1.pack(fill=tk.BOTH,expand=True)

#menu
frame2=tk.Frame(root,width=800,height=800,background="#725E82")
frame2.pack(fill=tk.BOTH,expand=True)
frame2.pack_forget()

# end frame


#create a map for snake
map=Maps(root,width=800,height=800)
map.pack()
map.pack_forget()







#handle event
gf.handleFrame1(frame1,frame2)
gf.handleFrame2(frame2,map)
gf.bind_event(root)
gf.update_snack(root,map,frame2)
gf.update_snack2(root, map,frame2)

root.mainloop()