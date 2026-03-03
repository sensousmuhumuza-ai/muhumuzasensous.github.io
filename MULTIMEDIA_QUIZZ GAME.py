import tkinter as tk
from tkinter import messagebox

# ------------------- QUESTIONS -------------------
questions = [
    ["Which of these is a multimedia element?",
     ["Text", "Sound", "Image", "All of the above"],
     "All of the above"],

    ["Which device is used to input audio?",
     ["Microphone", "Keyboard", "Monitor", "Printer"],
     "Microphone"],

    ["Which software can be used to edit images?",
     ["Photoshop", "Excel", "Word", "Notepad"],
     "Photoshop"],

    ["Which one is NOT a type of multimedia?",
     ["Text", "Audio", "Spreadsheet", "Video"],
     "Spreadsheet"],

    ["Which language is commonly used for multimedia web pages?",
     ["HTML", "Python", "C", "Java"],
     "HTML"]
]

# ------------------- VARIABLES -------------------
score = 0
question_index = 0

# ------------------- FUNCTIONS -------------------
def load_question():
    """Load the current question and options"""
    global question_index
    if question_index < len(questions):
        question_label.config(text=questions[question_index][0])
        options = questions[question_index][1]
        for i in range(4):
            buttons[i].config(text=options[i])
    else:
        messagebox.showinfo("Quiz Finished", f"Your Final Score: {score} / {len(questions)}")
        window.destroy()

def check_answer(selected):
    """Check if selected answer is correct"""
    global score, question_index
    correct_answer = questions[question_index][2]

    if selected == correct_answer:
        score += 1
        messagebox.showinfo("Result", "✅ Correct Answer!")
    else:
        messagebox.showinfo("Result", "❌ Wrong Answer!")

    question_index += 1
    load_question()

# ------------------- GUI SETUP -------------------
window = tk.Tk()
window.title("Multimedia Quiz Game")
window.geometry("600x400")
window.configure(bg="lightblue")

# Title
title_label = tk.Label(window,
                       text="WELCOME TO MULTIMEDIA QUIZ GAME",
                       font=("Arial", 16, "bold"),
                       bg="lightblue")
title_label.pack(pady=10)

# Question Label
question_label = tk.Label(window,
                          text="",
                          font=("Arial", 14),
                          bg="lightblue")
question_label.pack(pady=20)

# Option Buttons
buttons = []
for i in range(4):
    btn = tk.Button(window,
                    text="",
                    width=25,
                    font=("Arial", 12),
                    command=lambda i=i: check_answer(buttons[i]["text"]))
    btn.pack(pady=5)
    buttons.append(btn)

# Start first question
load_question()

# Run the GUI
window.mainloop()
