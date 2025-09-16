from tkinter import *
import random

window = Tk()
window.geometry("520x450")
window.title("Rock Paper Scissor")
window.config(bg="#d1d9dc")

#Functions
user_score = 0
com_score = 0
com_choice = ["rock","paper","scissor"]
emojis = {'rock' : '🪨','paper' : '📃','scissor' : '✂️'}

def play(user_choice):
    global user_score
    global com_score
    computer_choice  = random.choice(com_choice)

    if user_choice == computer_choice:
        result.set(f" Computer: {computer_choice} {emojis[computer_choice]} \n It's Tie 🤦")
    elif user_choice == 'rock' and computer_choice == 'scissor' \
        or user_choice == 'paper' and computer_choice == 'rock' \
        or user_choice == 'scissor' and computer_choice == 'paper':
        user_score += 1
        result.set(f"Computer : {computer_choice} {emojis[computer_choice]} \n You Win 🏆")
    else:
        com_score += 1
        result.set(f"Computer : {computer_choice} {emojis[computer_choice]} \n You Lose ❌")
        
    update_score()

def update_score():
    score_label.config(text=f"🥷Player : {user_score}   Computer🖥️: {com_score}")

def reset():
    global user_score,com_score
    user_score = 0
    com_score = 0
    result.set("Make Your Move !")
    update_score()

Label(window,text="🎮 Rock Paper Scissor 🎮",font=("Arial",20,"bold"),fg="#03045e",bg="#d1d9dc").grid(row=0,column=1,padx=80,pady=10)

score_label = Label(window,text="🥷Player : 0   Computer🖥️: 0",font=("Arial",18,"bold"),fg="#00c86e",bg="#d1d9dc")
score_label.place(x=70,y=100)

Button(window,text="Rock🪨",font=("Arial",15,"bold"),bg="#ccd5ae",fg="black",width=10,command=lambda:play('rock')).place(x=60,y=180)
Button(window,text="Paper📃",font=("Arial",15,"bold"),bg="#ccd5ae",fg="black",width=10,command=lambda:play('paper')).place(x=200,y=180)
Button(window,text="Scissor✂️",font=("Arial",15,"bold"),bg="#ccd5ae",fg="black",width=10,command=lambda:play('scissor')).place(x=340,y=180)

result = StringVar()
result.set("Make Your Move !")

Label(window,textvariable=result,font=("Arial",15,"bold"),fg="black",bg="#d1d9dc").place(x=170,y=250)

Button(window,text="Reset",font=("Arial",15,"bold"),bg="orange",fg="white",width=8,command=reset).place(x=100,y=350)
Button(window,text="Exit",font=("Arial",15,"bold"),bg="red",fg="white",width=8,command=window.destroy).place(x=250,y=350)

window.mainloop()