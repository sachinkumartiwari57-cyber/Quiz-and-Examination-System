import tkinter as tk
from tkinter import messagebox

# ---------------- QUIZ QUESTIONS ----------------
questions = [
    {
        "question": "1. What does CPU stand for?",
        "options": ["Central Processing Unit", "Computer Personal Unit",
                    "Central Program Utility", "Control Processing User"],
        "answer": "Central Processing Unit"
    },
    {
        "question": "2. Which language is used for Python programming?",
        "options": ["HTML", "Python", "CSS", "SQL"],
        "answer": "Python"
    },
    {
        "question": "3. Which data type stores True or False?",
        "options": ["Integer", "String", "Boolean", "Float"],
        "answer": "Boolean"
    },
    {
        "question": "4. Which keyword is used to define a function in Python?",
        "options": ["function", "define", "def", "fun"],
        "answer": "def"
    },
    {
        "question": "5. Which symbol is used for comments in Python?",
        "options": ["//", "#", "/*", "&"],
        "answer": "#"
    },
    {
        "question": "6. Which function displays output in Python?",
        "options": ["input()", "show()", "print()", "display()"],
        "answer": "print()"
    },
    {
        "question": "7. Which collection stores data in key-value pairs?",
        "options": ["List", "Tuple", "Dictionary", "Set"],
        "answer": "Dictionary"
    },
    {
        "question": "8. Which loop repeats while a condition is true?",
        "options": ["for", "while", "if", "switch"],
        "answer": "while"
    },
    {
        "question": "9. Which library is used to create a GUI in this project?",
        "options": ["Tkinter", "NumPy", "Pandas", "Matplotlib"],
        "answer": "Tkinter"
    },
    {
        "question": "10. Which operator checks equality in Python?",
        "options": ["=", "==", "!=", ">="],
        "answer": "=="
    }
]


class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Quiz and Examination System")
        self.root.geometry("720x520")
        self.root.resizable(False, False)
        self.root.configure(bg="#f2f5fa")

        self.current_question = 0
        self.score = 0
        self.selected_answer = tk.StringVar()

        self.show_welcome_screen()

    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def show_welcome_screen(self):
        self.clear_screen()

        tk.Label(
            self.root, text="QUIZ AND EXAMINATION SYSTEM",
            font=("Arial", 22, "bold"), bg="#f2f5fa", fg="#183153"
        ).pack(pady=(75, 20))

        tk.Label(
            self.root, text="Test your Python knowledge!",
            font=("Arial", 14), bg="#f2f5fa", fg="#444444"
        ).pack(pady=10)

        tk.Label(
            self.root, text="Total Questions: 10    |    Marks: 1 per question",
            font=("Arial", 12), bg="#f2f5fa"
        ).pack(pady=15)

        tk.Button(
            self.root, text="START QUIZ", font=("Arial", 14, "bold"),
            bg="#2457a7", fg="white", width=18, height=2,
            command=self.start_quiz
        ).pack(pady=30)

        tk.Label(
            self.root, text="Developed using Python and Tkinter",
            font=("Arial", 10), bg="#f2f5fa", fg="#666666"
        ).pack(side="bottom", pady=20)

    def start_quiz(self):
        self.current_question = 0
        self.score = 0
        self.show_question()

    def show_question(self):
        self.clear_screen()
        self.selected_answer.set("")

        question_data = questions[self.current_question]

        tk.Label(
            self.root, text="QUIZ AND EXAMINATION SYSTEM",
            font=("Arial", 18, "bold"), bg="#f2f5fa", fg="#183153"
        ).pack(pady=20)

        tk.Label(
            self.root,
            text=f"Question {self.current_question + 1} of {len(questions)}",
            font=("Arial", 12, "bold"), bg="#f2f5fa", fg="#2457a7"
        ).pack(pady=5)

        tk.Label(
            self.root, text=question_data["question"],
            font=("Arial", 15, "bold"), bg="#f2f5fa",
            wraplength=630, justify="left"
        ).pack(anchor="w", padx=45, pady=(35, 20))

        for option in question_data["options"]:
            tk.Radiobutton(
                self.root, text=option, variable=self.selected_answer,
                value=option, font=("Arial", 12), bg="#f2f5fa",
                activebackground="#f2f5fa", anchor="w",
                padx=15, pady=7
            ).pack(anchor="w", padx=65)

        button_text = "SUBMIT" if self.current_question == len(questions) - 1 else "NEXT"
        tk.Button(
            self.root, text=button_text, font=("Arial", 12, "bold"),
            bg="#2457a7", fg="white", width=15,
            command=self.submit_answer
        ).pack(pady=35)

    def submit_answer(self):
        selected = self.selected_answer.get()

        if not selected:
            messagebox.showwarning("No Answer", "Please select an option.")
            return

        correct_answer = questions[self.current_question]["answer"]

        if selected == correct_answer:
            self.score += 1

        self.current_question += 1

        if self.current_question < len(questions):
            self.show_question()
        else:
            self.show_result()

    def show_result(self):
        self.clear_screen()

        percentage = (self.score / len(questions)) * 100

        tk.Label(
            self.root, text="QUIZ COMPLETED!",
            font=("Arial", 22, "bold"), bg="#f2f5fa", fg="#183153"
        ).pack(pady=(65, 25))

        tk.Label(
            self.root, text=f"Your Score: {self.score} / {len(questions)}",
            font=("Arial", 20, "bold"), bg="#f2f5fa", fg="#2457a7"
        ).pack(pady=12)

        tk.Label(
            self.root, text=f"Percentage: {percentage:.1f}%",
            font=("Arial", 16), bg="#f2f5fa"
        ).pack(pady=8)

        if percentage >= 80:
            result_message = "Excellent performance!"
        elif percentage >= 50:
            result_message = "Good effort! Keep practising."
        else:
            result_message = "Keep learning and try again."

        tk.Label(
            self.root, text=result_message, font=("Arial", 14),
            bg="#f2f5fa", fg="#333333"
        ).pack(pady=15)

        tk.Button(
            self.root, text="RESTART QUIZ", font=("Arial", 12, "bold"),
            bg="#2457a7", fg="white", width=18,
            command=self.start_quiz
        ).pack(pady=20)

        tk.Button(
            self.root, text="EXIT", font=("Arial", 11),
            command=self.root.destroy, width=12
        ).pack(pady=5)


if __name__ == "__main__":
    window = tk.Tk()
    app = QuizApp(window)
    window.mainloop()
