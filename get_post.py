import requests
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import json
from threading import Thread

class ClassroomGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("📥 Student Homework Submission Portal")
        self.root.geometry("800x600")
        
        # Initialize data
        self.students = [
            {"name": "Patrick", "subject": "math", "chapter": "5"},
            {"name": "Linh", "subject": "science", "chapter": "3"},
            {"name": "Ali", "subject": "history", "chapter": "2"}
        ]
        self.submissions = {}
        
        self.create_widgets()
        self.refresh_student_list()
        self.update_leaderboard()
    
    def create_widgets(self):
        # Create notebook for tabs
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Tab 1: Student Management
        student_frame = ttk.Frame(notebook)
        notebook.add(student_frame, text="Students")
        
        # Student list
        ttk.Label(student_frame, text="Students:").pack(anchor='w', pady=(10, 5))
        self.student_listbox = tk.Listbox(student_frame, height=6)
        self.student_listbox.pack(fill='x', padx=10, pady=(0, 10))
        
        # Add new student frame
        add_frame = ttk.LabelFrame(student_frame, text="Add New Student", padding="10")
        add_frame.pack(fill='x', padx=10, pady=(0, 10))
        
        ttk.Label(add_frame, text="Name:").grid(row=0, column=0, sticky='w', padx=(0, 5))
        self.name_var = tk.StringVar()
        ttk.Entry(add_frame, textvariable=self.name_var, width=20).grid(row=0, column=1, padx=(0, 10))
        
        ttk.Label(add_frame, text="Subject:").grid(row=0, column=2, sticky='w', padx=(0, 5))
        self.subject_var = tk.StringVar()
        ttk.Entry(add_frame, textvariable=self.subject_var, width=15).grid(row=0, column=3, padx=(0, 10))
        
        ttk.Label(add_frame, text="Chapter:").grid(row=0, column=4, sticky='w', padx=(0, 5))
        self.chapter_var = tk.StringVar()
        ttk.Entry(add_frame, textvariable=self.chapter_var, width=10).grid(row=0, column=5, padx=(0, 10))
        
        ttk.Button(add_frame, text="Add Student", command=self.add_student).grid(row=0, column=6)
        
        # Tab 2: Questions (GET)
        question_frame = ttk.Frame(notebook)
        notebook.add(question_frame, text="Ask Questions")
        
        ttk.Label(question_frame, text="Select student to ask question:").pack(anchor='w', pady=(10, 5))
        self.question_student_var = tk.StringVar()
        self.question_combo = ttk.Combobox(question_frame, textvariable=self.question_student_var, state="readonly")
        self.question_combo.pack(fill='x', padx=10, pady=(0, 10))
        
        ttk.Button(question_frame, text="Ask Question (GET)", command=self.ask_question).pack(pady=10)
        
        ttk.Label(question_frame, text="Response:").pack(anchor='w', padx=10)
        self.question_response = scrolledtext.ScrolledText(question_frame, height=15)
        self.question_response.pack(fill='both', expand=True, padx=10, pady=(0, 10))
        
        # Tab 3: Homework (POST)
        homework_frame = ttk.Frame(notebook)
        notebook.add(homework_frame, text="Submit Your Homework")
        
        ttk.Label(homework_frame, text="Select student to submit homework:").pack(anchor='w', pady=(10, 5))
        self.homework_student_var = tk.StringVar()
        self.homework_combo = ttk.Combobox(homework_frame, textvariable=self.homework_student_var, state="readonly")
        self.homework_combo.pack(fill='x', padx=10, pady=(0, 10))
        
        ttk.Button(homework_frame, text="📤 Submit to Teacher", command=self.submit_homework).pack(pady=10)
        
        ttk.Label(homework_frame, text="Response:").pack(anchor='w', padx=10)
        self.homework_response = scrolledtext.ScrolledText(homework_frame, height=15)
        self.homework_response.pack(fill='both', expand=True, padx=10, pady=(0, 10))
        
        # Tab 4: Leaderboard
        leaderboard_frame = ttk.Frame(notebook)
        notebook.add(leaderboard_frame, text="Leaderboard")
        
        ttk.Label(leaderboard_frame, text="📊 Your Submission Stats:").pack(anchor='w', pady=(10, 5))
        self.leaderboard_text = scrolledtext.ScrolledText(leaderboard_frame, height=10)
        self.leaderboard_text.pack(fill='both', expand=True, padx=10, pady=(0, 10))
        
        ttk.Button(leaderboard_frame, text="Refresh Leaderboard", command=self.update_leaderboard).pack(pady=10)
        
        # Tab 5: Run All
        run_all_frame = ttk.Frame(notebook)
        notebook.add(run_all_frame, text="Run Simulation")
        
        ttk.Label(run_all_frame, text="Run the complete classroom simulation:").pack(anchor='w', pady=(10, 5))
        ttk.Button(run_all_frame, text="🚀 Run All Students", command=self.run_all_simulation).pack(pady=20)
        
        ttk.Label(run_all_frame, text="Simulation Log:").pack(anchor='w', padx=10)
        self.simulation_log = scrolledtext.ScrolledText(run_all_frame, height=20)
        self.simulation_log.pack(fill='both', expand=True, padx=10, pady=(0, 10))
    
    def add_student(self):
        name = self.name_var.get().strip()
        subject = self.subject_var.get().strip()
        chapter = self.chapter_var.get().strip()
        
        if name and subject and chapter:
            student = {"name": name, "subject": subject, "chapter": chapter}
            self.students.append(student)
            self.refresh_student_list()
            self.name_var.set("")
            self.subject_var.set("")
            self.chapter_var.set("")
        else:
            messagebox.showerror("Error", "Please fill all fields")
    
    def refresh_student_list(self):
        self.student_listbox.delete(0, tk.END)
        student_names = []
        
        for student in self.students:
            display_text = student['name']
            self.student_listbox.insert(tk.END, display_text)
            student_names.append(student['name'])
        
        self.question_combo['values'] = student_names
        self.homework_combo['values'] = student_names
    
    def get_selected_student(self, student_name):
        for student in self.students:
            if student['name'] == student_name:
                return student
        return None
    
    def ask_question(self):
        student_name = self.question_student_var.get()
        if not student_name:
            messagebox.showerror("Error", "Please select a student")
            return
        
        student = self.get_selected_student(student_name)
        if student:
            def make_request():
                try:
                    params = {"chapter": student["chapter"], "subject": student["subject"]}
                    response = requests.get("https://httpbin.org/get", params=params)
                    
                    result = f"📚 {student['name']} asked about {student['subject']} Chapter {student['chapter']}\n\n"
                    result += f"GET Request URL: {response.url}\n\n"
                    result += f"Teacher saw parameters:\n{json.dumps(response.json()['args'], indent=2)}\n\n"
                    result += f"Full Response:\n{json.dumps(response.json(), indent=2)}"
                    
                    self.root.after(0, lambda: self.display_question_response(result))
                except Exception as e:
                    self.root.after(0, lambda: self.display_question_response(f"Error: {str(e)}"))
            
            Thread(target=make_request, daemon=True).start()
            self.question_response.delete(1.0, tk.END)
            self.question_response.insert(tk.END, "Making GET request...")
    
    def display_question_response(self, text):
        self.question_response.delete(1.0, tk.END)
        self.question_response.insert(tk.END, text)
    
    def submit_homework(self):
        student_name = self.homework_student_var.get()
        if not student_name:
            messagebox.showerror("Error", "Please select a student")
            return
        
        student = self.get_selected_student(student_name)
        if student:
            def make_request():
                try:
                    payload = {
                        "student_name": student["name"],
                        "assignment": f"Answers for Chapter {student['chapter']}",
                        "subject": student["subject"]
                    }
                    response = requests.post("https://httpbin.org/post", data=payload)
                    
                    # Track submission
                    name = student["name"]
                    self.submissions[name] = self.submissions.get(name, 0) + 1
                    
                    result = f"📝 {student['name']} submitted homework for {student['subject']}\n\n"
                    result += f"Teacher received form data:\n{json.dumps(response.json()['form'], indent=2)}\n\n"
                    result += f"Full Response:\n{json.dumps(response.json(), indent=2)}"
                    
                    self.root.after(0, lambda: self.display_homework_response(result))
                    self.root.after(0, self.update_leaderboard)
                except Exception as e:
                    self.root.after(0, lambda: self.display_homework_response(f"Error: {str(e)}"))
            
            Thread(target=make_request, daemon=True).start()
            self.homework_response.delete(1.0, tk.END)
            self.homework_response.insert(tk.END, "Making POST request...")
    
    def display_homework_response(self, text):
        self.homework_response.delete(1.0, tk.END)
        self.homework_response.insert(tk.END, text)
    
    def update_leaderboard(self):
        self.leaderboard_text.delete(1.0, tk.END)
        if self.submissions:
            for name, count in sorted(self.submissions.items(), key=lambda x: x[1], reverse=True):
                self.leaderboard_text.insert(tk.END, f"{name}: {count} submission(s)\n")
        else:
            self.leaderboard_text.insert(tk.END, "No submissions yet!")
    
    def run_all_simulation(self):
        def run_simulation():
            self.root.after(0, lambda: self.simulation_log.delete(1.0, tk.END))
            self.root.after(0, lambda: self.simulation_log.insert(tk.END, "🎓 Welcome to the Classroom Simulation!\n\n"))
            
            for student in self.students:
                try:
                    # Ask question
                    params = {"chapter": student["chapter"], "subject": student["subject"]}
                    response = requests.get("https://httpbin.org/get", params=params)
                    log_msg = f"📚 {student['name']} asked about {student['subject']} Chapter {student['chapter']}\n"
                    log_msg += f"Teacher saw: {response.json()['args']}\n\n"
                    self.root.after(0, lambda msg=log_msg: self.simulation_log.insert(tk.END, msg))
                    
                    # Submit homework
                    payload = {
                        "student_name": student["name"],
                        "assignment": f"Answers for Chapter {student['chapter']}",
                        "subject": student["subject"]
                    }
                    response = requests.post("https://httpbin.org/post", data=payload)
                    log_msg = f"📝 {student['name']} submitted homework for {student['subject']}\n"
                    log_msg += f"Teacher received: {response.json()['form']}\n\n"
                    self.root.after(0, lambda msg=log_msg: self.simulation_log.insert(tk.END, msg))
                    
                    # Track submission
                    name = student["name"]
                    self.submissions[name] = self.submissions.get(name, 0) + 1
                    
                except Exception as e:
                    error_msg = f"Error with {student['name']}: {str(e)}\n\n"
                    self.root.after(0, lambda msg=error_msg: self.simulation_log.insert(tk.END, msg))
            
            # Show final leaderboard
            self.root.after(0, lambda: self.simulation_log.insert(tk.END, "\n🏆 Final Leaderboard:\n"))
            for name, count in sorted(self.submissions.items(), key=lambda x: x[1], reverse=True):
                leaderboard_msg = f"{name}: {count} submission(s)\n"
                self.root.after(0, lambda msg=leaderboard_msg: self.simulation_log.insert(tk.END, msg))
            
            self.root.after(0, self.update_leaderboard)
        
        Thread(target=run_simulation, daemon=True).start()

if __name__ == "__main__":
    root = tk.Tk()
    app = ClassroomGUI(root)
    root.mainloop()