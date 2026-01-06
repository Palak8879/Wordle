import tkinter as tk
import random
from tkinter import messagebox

words = ["carve", "crave", "eight", "light", "gorge"]
max_guess_num = 6
color = {'c': 'green', 'p': 'yellow', 'a': 'gray'}

def pick_word():
    return random.choice(words).upper()

def check_word(p_choice, word):
    answer = []
    for i, letter in enumerate(p_choice):
        if letter==word[i]:
            answer.append((letter, 'c'))
        elif letter in word:
            answer.append((letter, 'p'))
        else:
            answer.append((letter, 'a'))
    return answer

def update_board(results, row, label):
    for col, (letter,result) in enumerate(results):
        tile = label[row][col]
        tile.config(text=letter,bg=color[result])

def check_guess(p_choice, word, label):
    guess = p_choice.get().upper()
    p_choice.delete(0,tk.END)
    if len(guess) != 5:
        messagebox.showerror("Error", "Invalid guess is not a 5 letter word")
        return
    result = check_word(guess, word)
    update_board(result,check_guess.guess_num, label)
    check_guess.guess_num += 1
    if guess == word:
        messagebox.showinfo("woo", "you win")
    elif check_guess.guess_num >= max_guess_num:
        messagebox.showinfo("game over", f"you lose. the word was{word}")

def main():
    screen = tk.Tk()
    screen.title("Wordle")
    check_guess.guess_num = 0
    word = pick_word()
    labels = []
    for i in range(max_guess_num):
        row = []
        for j in range(5):
            label = tk.Label(screen,row, text="",width=3,height=1,bg="lightgray",font=("Arial",18,"bold"),borderwidth=2,relief="ridge")
            label.grid(row=i,column=j)
            row.append(label)
        labels.append(row)
    
    p_choice = tk.Entry(screen,width=20)
    p_choice.grid(row=max_guess_num,column=0,columnspan=5)
    check_button = tk.Button(screen,text="guess",command=lambda:check_guess(p_choice,word,labels))
    check_button.grid(row=max_guess_num+1,column=0,columnspan=5)
    screen.mainloop()

main()