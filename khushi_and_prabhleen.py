import tkinter as tk
import random

# ---------------- Core Game Logic ----------------
choices = ["Rock", "Paper", "Scissors"]
player_score = 0
computer_score = 0


def play(player_choice):
    """Handles player's move and updates the UI with results."""
    global player_score, computer_score

    computer_choice = random.choice(choices)

    # Determine winner
    if player_choice == computer_choice:
        result = "It's a Tie!"
        color = "#d79921"
    elif (
        (player_choice == "Rock" and computer_choice == "Scissors")
        or (player_choice == "Paper" and computer_choice == "Rock")
        or (player_choice == "Scissors" and computer_choice == "Paper")
    ):
        result = "You Win!"
        color = "#a3be8c"
        player_score += 1
    else:
        result = "You Lose!"
        color = "#bf616a"
        computer_score += 1

    # Update labels
    player_label.config(text=f"🧍 You: {player_choice}")
    computer_label.config(text=f"🤖 Computer: {computer_choice}")
    result_label.config(text=result, fg=color)
    score_label.config(
        text=f"Score — You: {player_score}   |   Computer: {computer_score}",
        fg="#f8f8f2",
    )


def reset_game():
    """Resets scores and clears labels."""
    global player_score, computer_score
    player_score = 0
    computer_score = 0
    player_label.config(text="🧍 You: —")
    computer_label.config(text="🤖 Computer: —")
    result_label.config(text="Make your move!", fg="#88c0d0")
    score_label.config(text="Score — You: 0   |   Computer: 0", fg="#f8f8f2")


# ---------------- GUI Setup ----------------
root = tk.Tk()
root.title("✊🖐️✌️ Rock Paper Scissors Game")
root.geometry("1200x800")
root.config(bg="#1e1e2e")

# Title
title_label = tk.Label(
    root,
    text="✊🖐️✌️ Rock – Paper – Scissors",
    font=("Segoe UI", 36, "bold"),
    fg="#81a1c1",
    bg="#1e1e2e",
)
title_label.pack(pady=40)

# Result section
result_label = tk.Label(
    root,
    text="Make your move!",
    font=("Segoe UI", 28, "bold"),
    fg="#88c0d0",
    bg="#1e1e2e",
)
result_label.pack(pady=30)

# Player & Computer choices
player_label = tk.Label(
    root,
    text="🧍 You: —",
    font=("Segoe UI", 26),
    bg="#1e1e2e",
    fg="white",
)
player_label.pack(pady=10)

computer_label = tk.Label(
    root,
    text="🤖 Computer: —",
    font=("Segoe UI", 26),
    bg="#1e1e2e",
    fg="white",
)
computer_label.pack(pady=10)

# Buttons for moves
btn_frame = tk.Frame(root, bg="#1e1e2e")
btn_frame.pack(pady=60)

# Common button style
button_style = {
    "font": ("Segoe UI Symbol", 30, "bold"),
    "width": 10,
    "height": 2,
    "relief": "flat",
    "bd": 0,
    "activebackground": "#4c566a",
    "activeforeground": "white",
}

# Adjusted spacing: use \u200A (hair space) and consistent padding
rock_btn = tk.Button(
    btn_frame,
    text="✊ Rock",  
    bg="#5e81ac",
    fg="white",
    command=lambda: play("Rock"),
    **button_style,
)
rock_btn.grid(row=0, column=0, padx=40)

paper_btn = tk.Button(
    btn_frame,
    text="🖐 Paper",  
    bg="#a3be8c",
    fg="white",
    command=lambda: play("Paper"),
    **button_style,
)
paper_btn.grid(row=0, column=1, padx=40)

scissors_btn = tk.Button(
    btn_frame,
    text="✌ Scissors",
    bg="#bf616a",
    fg="white",
    command=lambda: play("Scissors"),
    **button_style,
)
scissors_btn.grid(row=0, column=2, padx=40)

# Score label
score_label = tk.Label(
    root,
    text="Score — You: 0   |   Computer: 0",
    font=("Segoe UI", 24, "bold"),
    bg="#1e1e2e",
    fg="#f8f8f2",
)
score_label.pack(pady=40)

# Reset button
reset_btn = tk.Button(
    root,
    text="🔁  Reset Game",
    command=reset_game,
    font=("Segoe UI", 20, "bold"),
    bg="#434c5e",
    fg="white",
    relief="flat",
    padx=25,
    pady=10,
)
reset_btn.pack(pady=10)

# Footer
footer = tk.Label(
    root,
    text="Made by Khushi Maindola and Prabhleen",
    font=("Segoe UI", 14),
    bg="#1e1e2e",
    fg="#888",
)
footer.pack(side="bottom", pady=15)

root.mainloop()
