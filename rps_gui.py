import tkinter as tk
import random
import sqlite3

# --- DATABASE SETUP ---
conn = sqlite3.connect('rps_scores.db')
cursor = conn.cursor()
cursor.execute('''
    CREATE TABLE IF NOT EXISTS scores (
        player TEXT,
        user_score INTEGER,
        comp_score INTEGER
    )
''')
conn.commit()

# --- GAME LOGIC ---
choices = {'R': 'Rock', 'P': 'Paper', 'S': 'Scissors'}
win_map = {'R': 'S', 'P': 'R', 'S': 'P'}
user_score = 0
comp_score = 0

def play(user_choice):
    global user_score, comp_score
    comp_choice = random.choice(list(choices.keys()))
    comp_label.config(text=f"Computer chose: {choices[comp_choice]}", fg="orange")

    if user_choice == comp_choice:
        result_label.config(text="It's a Tie!", fg="gray")
    elif win_map[user_choice] == comp_choice:
        user_score += 1
        result_label.config(text="You Win!", fg="green")
    else:
        comp_score += 1
        result_label.config(text="You Lose!", fg="red")

    score_label.config(text=f"Score - You: {user_score} | Computer: {comp_score}", fg="blue")

def reset_game():
    global user_score, comp_score
    user_score = 0
    comp_score = 0
    comp_label.config(text="Computer chose: ", fg="black")
    result_label.config(text="Make your move!", fg="black")
    score_label.config(text="Score - You: 0 | Computer: 0", fg="black")

def save_score():
    player = name_entry.get().strip()
    if player:
        cursor.execute("INSERT INTO scores (player, user_score, comp_score) VALUES (?, ?, ?)",
                       (player, user_score, comp_score))
        conn.commit()
        result_label.config(text=f"Score saved for {player}!", fg="purple")
    else:
        result_label.config(text="Enter your name to save score.", fg="red")

# --- GUI SETUP ---
root = tk.Tk()
root.title("Rock Paper Scissors - Fullscreen Edition")
root.attributes('-fullscreen', True)  # Enable fullscreen

# Styling
font_title = ("Helvetica", 28, "bold")
font_label = ("Helvetica", 20)
font_button = ("Helvetica", 18)

# Layout
tk.Label(root, text="Rock Paper Scissors", font=font_title, pady=20).pack()

tk.Label(root, text="Enter your name:", font=font_label).pack()
name_entry = tk.Entry(root, font=font_button, width=20)
name_entry.pack(pady=10)

tk.Label(root, text="Choose your move:", font=font_label).pack(pady=10)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Rock", font=font_button, width=12, command=lambda: play('R')).grid(row=0, column=0, padx=10)
tk.Button(btn_frame, text="Paper", font=font_button, width=12, command=lambda: play('P')).grid(row=0, column=1, padx=10)
tk.Button(btn_frame, text="Scissors", font=font_button, width=12, command=lambda: play('S')).grid(row=0, column=2, padx=10)

comp_label = tk.Label(root, text="Computer chose: ", font=font_label)
comp_label.pack(pady=10)

result_label = tk.Label(root, text="Make your move!", font=font_label)
result_label.pack(pady=5)

score_label = tk.Label(root, text="Score - You: 0 | Computer: 0", font=font_label)
score_label.pack(pady=5)

tk.Button(root, text="Replay", font=font_button, bg="lightblue", command=reset_game).pack(pady=10)
tk.Button(root, text="Save Score", font=font_button, bg="lightgreen", command=save_score).pack(pady=5)
tk.Button(root, text="Exit", font=font_button, bg="salmon", command=root.destroy).pack(pady=20)

root.mainloop()


