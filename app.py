import tkinter as tk
from tkinter import messagebox

# Global variables
current_player = "X"
winner = False
buttons = []

def check_winner():
    global winner
    win_combinations = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]

    for combo in win_combinations:
        if buttons[combo[0]]["text"] == buttons[combo[1]]["text"] == buttons[combo[2]]["text"] != "":
            buttons[combo[0]].config(bg="green")
            buttons[combo[1]].config(bg="green")
            buttons[combo[2]].config(bg="green")
            messagebox.showinfo("Tic-Tac-Toe", f"Player {buttons[combo[0]]['text']} wins!")
            winner = True
            root.quit()

def button_click(index):
    global winner
    if buttons[index]["text"] == "" and not winner:
        buttons[index]["text"] = current_player
        check_winner()
        toggle_player()

def toggle_player():
    global current_player
    current_player = "O" if current_player == "X" else "X"
    label.config(text=f"Player {current_player}'s turn")

# Main window
root = tk.Tk()
root.title("Tic-Tac-Toe")
root.geometry("300x350")

label = tk.Label(root, text="Player X's turn", font=("Arial", 16))
label.pack(pady=10)

frame = tk.Frame(root)
frame.pack()

# Create 9 buttons
for i in range(9):
    btn = tk.Button(
        frame,
        text="",
        font=("Arial", 20),
        width=5,
        height=2,
        command=lambda i=i: button_click(i)
    )
    btn.grid(row=i//3, column=i%3)
    buttons.append(btn)

root.mainloop()
