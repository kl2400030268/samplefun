import tkinter as tk
import random

# Create main window
window = tk.Tk()
window.title("✊ Rock ✋ Paper ✌ Scissors")
window.geometry("400x400")
window.config(bg="#ffe6f0")

# Options
choices = ["Rock", "Paper", "Scissors"]

# Functions
def play(player_choice):
    computer_choice = random.choice(choices)
    result = ""
    
    if player_choice == computer_choice:
        result = "It's a Tie!"
    elif (
        (player_choice == "Rock" and computer_choice == "Scissors") or
        (player_choice == "Paper" and computer_choice == "Rock") or
        (player_choice == "Scissors" and computer_choice == "Paper")
    ):
        result = "You Win! 🎉"
    else:
        result = "You Lose! 😢"

    result_label.config(text=f"🧍 You: {player_choice}\n💻 Computer: {computer_choice}\n\n{result}")

# UI Elements
title = tk.Label(window, text="Rock Paper Scissors", font=("Comic Sans MS", 20), bg="#ffe6f0", fg="#6a0572")
title.pack(pady=20)

# Buttons
button_frame = tk.Frame(window, bg="#ffe6f0")
button_frame.pack()

rock_btn = tk.Button(button_frame, text="✊ Rock", font=("Comic Sans MS", 14), bg="#ff99cc", fg="white", width=10,
                     command=lambda: play("Rock"))
paper_btn = tk.Button(button_frame, text="✋ Paper", font=("Comic Sans MS", 14), bg="#ff99cc", fg="white", width=10,
                      command=lambda: play("Paper"))
scissors_btn = tk.Button(button_frame, text="✌ Scissors", font=("Comic Sans MS", 14), bg="#ff99cc", fg="white", width=10,
                         command=lambda: play("Scissors"))

rock_btn.grid(row=0, column=0, padx=10, pady=10)
paper_btn.grid(row=0, column=1, padx=10, pady=10)
scissors_btn.grid(row=0, column=2, padx=10, pady=10)

# Result Label
result_label = tk.Label(window, text="", font=("Comic Sans MS", 14), bg="#ffe6f0", fg="#6a0572")
result_label.pack(pady=20)

# Start the GUI loop
window.mainloop()
