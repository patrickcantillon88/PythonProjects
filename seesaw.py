import tkinter as tk
from tkinter import ttk

# === Immutable Tuples ===
student = ("STU1984", "Alice Johnson", "2nd Grade")
assignment = ("ASSGN402", "Draw Your Pet", "Art", "2025-08-02")

# === Lists of Tuples ===
portfolio = [
    ("IMG001", "dog_drawing.jpg", "image", "2025-08-01", assignment[0]),
    ("AUD001", "reflection_audio.mp3", "audio", "2025-08-01", assignment[0])
]

comments = [
    ("CMT001", "Great use of colors!", "TCH489", "2025-08-01 10:12"),
    ("CMT002", "Love how you explained your drawing.", "TCH489", "2025-08-01 10:15")
]

# === GUI Setup ===
root = tk.Tk()
root.title("Seesaw Portfolio Viewer")

# === Student Info ===
student_frame = ttk.LabelFrame(root, text="Student Info")
student_frame.pack(padx=10, pady=5, fill="x")

ttk.Label(student_frame, text=f"Name: {student[1]}").pack(anchor="w")
ttk.Label(student_frame, text=f"Grade: {student[2]}").pack(anchor="w")

# === Assignment Info ===
assignment_frame = ttk.LabelFrame(root, text="Assignment Info")
assignment_frame.pack(padx=10, pady=5, fill="x")

ttk.Label(assignment_frame, text=f"Title: {assignment[1]}").pack(anchor="w")
ttk.Label(assignment_frame, text=f"Subject: {assignment[2]}").pack(anchor="w")
ttk.Label(assignment_frame, text=f"Due: {assignment[3]}").pack(anchor="w")

# === Submissions ===
submission_frame = ttk.LabelFrame(root, text="Submissions")
submission_frame.pack(padx=10, pady=5, fill="x")

for s in portfolio:
    ttk.Label(submission_frame, text=f"{s[1]} ({s[2]}) on {s[3]}").pack(anchor="w")

# === Comments ===
comment_frame = ttk.LabelFrame(root, text="Teacher Comments")
comment_frame.pack(padx=10, pady=5, fill="x")

for c in comments:
    ttk.Label(comment_frame, text=f"[{c[3]}] {c[2]}: {c[1]}").pack(anchor="w")

# === Launch the GUI ===
root.mainloop()

