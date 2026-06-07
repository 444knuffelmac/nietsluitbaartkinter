import tkinter as tk
import random
from pygame import mixer
#from pynput.keyboard import Key, Listener
import keyboard
mixer.init()
sound = mixer.Sound("you-are-an-idiot.mp3")
enditall = False
"""def verplaatst(moved):
    if not moved:
        moved= True
        return moved
    allessluiten()
    return moved"""


def enditalltrue():
    global enditall
    enditall = True

# noinspection PyTypeChecker
def closeyourself():
    if enditall:
        root.destroy()
        return
    tk.Tk.after(root, ms=33, func=closeyourself)
keyboard.on_press_key("esc", lambda _: enditalltrue())
def update(ind,labeltochange,windowwhereitison):
    frame = frames[ind]
    ind += 4
    if ind == frameCnt:
        ind = 0
    labeltochange.configure(image=frame)
    windowwhereitison.after(430, update, ind,labeltochange,windowwhereitison)
def move_window(windowwhereitison,widthmovement,heightmovement,locationx,locationy):
    if enditall:
        windowwhereitison.destroy()
        return
    if widthmovement < 0:
        if (x:=locationx+widthmovement) < 0:
            locationx = -x
            widthmovement = -widthmovement
        else:
            locationx += widthmovement
    else:
        if (x:=locationx+widthmovement) > 1620:
            locationx = 1620-(x-1620)
            widthmovement = -widthmovement
        else:
            locationx+= widthmovement
    if heightmovement < 0:
        if (x:=locationy+heightmovement) < 0:
            locationy = -x
            heightmovement = -heightmovement
        else:
            locationy += heightmovement
    else:
        if (x:=locationy+heightmovement) > 780:
            locationy = 780-(x-780)
            heightmovement = -heightmovement
        else:
            locationy+= heightmovement

    windowwhereitison.geometry(f"300x300+{round(locationx)}+{round(locationy)}")
    windowwhereitison.after(33, move_window,windowwhereitison,widthmovement,heightmovement,locationx,locationy)

def newwindow():
    rootwindow = tk.Toplevel(root)
    rootwindow.title("You are an idiot")
    rootwindow.protocol("WM_DELETE_WINDOW", allessluiten)
    x = random.randint(0, 1620)
    y = random.randint(0, 780)
    rootwindow.geometry(f"300x300+{x}+{y}")
    rootwindow.resizable(False, False)
    rootwindow.attributes("-toolwindow", True)
    labeled = tk.Label(rootwindow)
    labeled.pack()
    root.after(0, update, 0, labeled, rootwindow)
    # labeled= tk.Label(rootwindow, image="the.gif")
    # labeled.place(relwidth=1, relheight=1)
    # rootwindow.bind(sequence="<Configure>",  func=lambda movedalready: verplaatst(movedalready))
    # noinspection PyTypeChecker
    tk.Tk.after(root, 33,
                func=lambda: move_window(rootwindow, ((random.random() * 16) - 8), ((random.random() * 16) - 8), x, y))
    # tk.Tk.after(root,ms=1000,func=allessluiten)
# noinspection PyTypeChecker
def allessluiten():
    for i in range(3):
        newwindow()

root = tk.Tk()
root.protocol("WM_DELETE_WINDOW", allessluiten)
root.geometry("300x300+810+390")
root.title("You are an idiot")
root.resizable(False, False)
root.attributes("-toolwindow", True)
frameCnt = 56
frames = [tk.PhotoImage(file='You_Are_An_Idiot_screen.gif',format = 'gif -index %i' %i) for i in range(frameCnt)]

label = tk.Label(root)
label.pack()
root.after(0, update, 0,label,root)
sound.play(loops=-1)
tk.Tk.after(root,ms=33,func=closeyourself)
#root.bind("<Configure>", func=lambda verplaatsted: verplaatst(verplaatsted))
root.mainloop()
