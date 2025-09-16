import tkinter as tk
from tkinter import ttk
from tkinter import scrolledtext
from randomuser import RandomUser
import pandas as pd
import requests
from PIL import Image, ImageTk
from io import BytesIO
import threading

class UserGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Random User Generator")
        self.root.geometry("1200x800")
        
        # Create main frame
        main_frame = ttk.Frame(root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Button to generate users
        btn_frame = ttk.Frame(main_frame)
        btn_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.generate_btn = ttk.Button(btn_frame, text="Generate 10 Random Users", command=self.generate_users)
        self.generate_btn.pack(side=tk.LEFT)
        
        # Create canvas and scrollbar for scrolling
        canvas = tk.Canvas(main_frame)
        scrollbar = ttk.Scrollbar(main_frame, orient="vertical", command=canvas.yview)
        self.scrollable_frame = ttk.Frame(canvas)
        
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Bind mouse wheel to canvas
        canvas.bind_all("<MouseWheel>", lambda e: canvas.yview_scroll(int(-1*(e.delta/120)), "units"))
        
        self.users_frame = self.scrollable_frame
        
        # Generate initial users
        self.generate_users()
    
    def get_users(self):
        users = []
        for user in RandomUser.generate_users(10):
            users.append({
                "Name": user.get_full_name(),
                "Gender": user.get_gender(),
                "City": user.get_city(),
                "State": user.get_state(),
                "Email": user.get_email(),
                "DOB": user.get_dob(),
                "Picture": user.get_picture()
            })
        return users
    
    def load_image_from_url(self, url, size=(80, 80)):
        try:
            response = requests.get(url, timeout=5)
            response.raise_for_status()
            image = Image.open(BytesIO(response.content))
            image = image.resize(size, Image.Resampling.LANCZOS)
            return ImageTk.PhotoImage(image)
        except Exception as e:
            print(f"Error loading image from {url}: {e}")
            # Create a placeholder image
            placeholder = Image.new('RGB', size, color='lightgray')
            return ImageTk.PhotoImage(placeholder)
    
    def create_user_card(self, user, row):
        # Create frame for each user
        card_frame = ttk.LabelFrame(self.users_frame, text=f"User {row + 1}", padding=10)
        card_frame.grid(row=row, column=0, sticky="ew", padx=5, pady=5)
        
        # Configure grid weight
        self.users_frame.grid_columnconfigure(0, weight=1)
        card_frame.grid_columnconfigure(1, weight=1)
        
        # Placeholder for image (will be loaded in thread)
        img_label = ttk.Label(card_frame, text="Loading...")
        img_label.grid(row=0, column=0, rowspan=6, padx=(0, 10), sticky="n")
        
        # User information
        info_frame = ttk.Frame(card_frame)
        info_frame.grid(row=0, column=1, sticky="ew")
        
        ttk.Label(info_frame, text=f"Name: {user['Name']}", font=("Arial", 12, "bold")).pack(anchor="w")
        ttk.Label(info_frame, text=f"Gender: {user['Gender']}").pack(anchor="w")
        ttk.Label(info_frame, text=f"Email: {user['Email']}").pack(anchor="w")
        ttk.Label(info_frame, text=f"Location: {user['City']}, {user['State']}").pack(anchor="w")
        ttk.Label(info_frame, text=f"Date of Birth: {user['DOB']}").pack(anchor="w")
        
        # Load image in a separate thread
        def load_image():
            photo = self.load_image_from_url(user['Picture'])
            # Update the label in the main thread
            self.root.after(0, lambda: img_label.configure(image=photo, text=""))
            # Keep a reference to prevent garbage collection
            img_label.image = photo
        
        threading.Thread(target=load_image, daemon=True).start()
    
    def generate_users(self):
        # Clear existing users
        for widget in self.users_frame.winfo_children():
            widget.destroy()
        
        # Show loading message
        loading_label = ttk.Label(self.users_frame, text="Generating users...", font=("Arial", 14))
        loading_label.pack(pady=20)
        
        def load_users():
            users = self.get_users()
            # Update UI in main thread
            self.root.after(0, lambda: self.display_users(users))
        
        # Generate users in a separate thread to prevent UI blocking
        threading.Thread(target=load_users, daemon=True).start()
    
    def display_users(self, users):
        # Clear loading message
        for widget in self.users_frame.winfo_children():
            widget.destroy()
        
        # Create user cards
        for i, user in enumerate(users):
            self.create_user_card(user, i)

if __name__ == "__main__":
    root = tk.Tk()
    app = UserGUI(root)
    root.mainloop()