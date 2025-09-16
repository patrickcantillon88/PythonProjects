import requests
import json
import tkinter as tk
from tkinter import ttk, scrolledtext

class PostAPIGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("POST API Tester")
        self.root.geometry("600x500")
        
        # Create main frame
        main_frame = ttk.Frame(root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # URL field
        ttk.Label(main_frame, text="URL:").grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        self.url_var = tk.StringVar(value="https://httpbin.org/post")
        url_entry = ttk.Entry(main_frame, textvariable=self.url_var, width=50)
        url_entry.grid(row=0, column=1, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 5))
        
        # Name field
        ttk.Label(main_frame, text="Name:").grid(row=1, column=0, sticky=tk.W, pady=(0, 5))
        self.name_var = tk.StringVar(value="Patrick")
        name_entry = ttk.Entry(main_frame, textvariable=self.name_var, width=30)
        name_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=(0, 5))
        
        # Job field
        ttk.Label(main_frame, text="Job:").grid(row=2, column=0, sticky=tk.W, pady=(0, 5))
        self.job_var = tk.StringVar(value="teacher")
        job_entry = ttk.Entry(main_frame, textvariable=self.job_var, width=30)
        job_entry.grid(row=2, column=1, sticky=(tk.W, tk.E), pady=(0, 5))
        
        # Send button
        send_button = ttk.Button(main_frame, text="Send POST Request", command=self.send_request)
        send_button.grid(row=3, column=0, columnspan=3, pady=(10, 10))
        
        # Response area
        ttk.Label(main_frame, text="Response:").grid(row=4, column=0, sticky=tk.W, pady=(0, 5))
        self.response_text = scrolledtext.ScrolledText(main_frame, width=70, height=20)
        self.response_text.grid(row=5, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        
        # Configure grid weights
        root.columnconfigure(0, weight=1)
        root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(5, weight=1)
    
    def send_request(self):
        try:
            # Clear previous response
            self.response_text.delete(1.0, tk.END)
            
            # Get values from fields
            url = self.url_var.get()
            name = self.name_var.get()
            job = self.job_var.get()
            
            # Create payload
            payload = {
                "name": name,
                "job": job
            }
            
            # Send POST request
            self.response_text.insert(tk.END, "Sending POST request...\n\n")
            self.root.update()
            
            response = requests.post(url, json=payload)
            
            # Check response
            if response.status_code == 200:
                self.response_text.insert(tk.END, "✅ POST request successful!\n\n")
                
                # Convert response to dictionary
                data = response.json()
                
                # Display full response
                self.response_text.insert(tk.END, "🌐 Full Response:\n")
                self.response_text.insert(tk.END, json.dumps(data, indent=4))
                self.response_text.insert(tk.END, "\n\n📦 Payload received by the server:\n")
                self.response_text.insert(tk.END, json.dumps(data['json'], indent=4))
            else:
                self.response_text.insert(tk.END, f"❌ Failed to POST.\n")
                self.response_text.insert(tk.END, f"Status Code: {response.status_code}\n")
                self.response_text.insert(tk.END, f"Response: {response.text}")
                
        except Exception as e:
            self.response_text.delete(1.0, tk.END)
            self.response_text.insert(tk.END, f"❌ Error: {str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = PostAPIGUI(root)
    root.mainloop()
    