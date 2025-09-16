import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import requests
import json

class APITesterGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("POST API Tester")
        self.root.geometry("600x500")
        
        # Create main frame
        main_frame = ttk.Frame(root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # URL input
        ttk.Label(main_frame, text="API URL:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.url_entry = ttk.Entry(main_frame, width=50)
        self.url_entry.grid(row=0, column=1, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        self.url_entry.insert(0, "https://httpbin.org/post")
        
        # Name input
        ttk.Label(main_frame, text="Name:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.name_entry = ttk.Entry(main_frame, width=30)
        self.name_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=5)
        self.name_entry.insert(0, "Patrick")
        
        # Job input
        ttk.Label(main_frame, text="Job:").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.job_entry = ttk.Entry(main_frame, width=30)
        self.job_entry.grid(row=2, column=1, sticky=(tk.W, tk.E), pady=5)
        self.job_entry.insert(0, "teacher")
        
        # Send button
        self.send_button = ttk.Button(main_frame, text="Send POST Request", command=self.send_request)
        self.send_button.grid(row=3, column=0, columnspan=2, pady=20)
        
        # Status label
        self.status_label = ttk.Label(main_frame, text="Ready to send request...")
        self.status_label.grid(row=4, column=0, columnspan=2, pady=5)
        
        # Response display
        ttk.Label(main_frame, text="Response:").grid(row=5, column=0, sticky=tk.W, pady=(10,5))
        self.response_text = scrolledtext.ScrolledText(main_frame, width=70, height=15)
        self.response_text.grid(row=6, column=0, columnspan=3, pady=5, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights for resizing
        root.columnconfigure(0, weight=1)
        root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(6, weight=1)
    
    def send_request(self):
        try:
            # Get values from inputs
            url = self.url_entry.get().strip()
            name = self.name_entry.get().strip()
            job = self.job_entry.get().strip()
            
            if not url:
                messagebox.showerror("Error", "Please enter a URL")
                return
            
            # Create payload
            payload = {
                "name": name,
                "job": job
            }
            
            # Update status
            self.status_label.config(text="Sending request...")
            self.send_button.config(state="disabled")
            self.root.update()
            
            # Send POST request
            response = requests.post(url, json=payload, timeout=10)
            
            # Clear previous response
            self.response_text.delete(1.0, tk.END)
            
            if response.status_code == 200:
                self.status_label.config(text="✅ POST request successful!")
                
                # Display response
                data = response.json()
                formatted_response = json.dumps(data, indent=4)
                self.response_text.insert(tk.END, formatted_response)
                
            else:
                self.status_label.config(text=f"❌ Request failed (Status: {response.status_code})")
                self.response_text.insert(tk.END, f"Status Code: {response.status_code}\n")
                self.response_text.insert(tk.END, f"Response: {response.text}")
                
        except requests.exceptions.RequestException as e:
            self.status_label.config(text="❌ Network error occurred")
            self.response_text.delete(1.0, tk.END)
            self.response_text.insert(tk.END, f"Error: {str(e)}")
            
        except Exception as e:
            self.status_label.config(text="❌ An error occurred")
            self.response_text.delete(1.0, tk.END)
            self.response_text.insert(tk.END, f"Error: {str(e)}")
            
        finally:
            # Re-enable button
            self.send_button.config(state="normal")

if __name__ == "__main__":
    root = tk.Tk()
    app = APITesterGUI(root)
    root.mainloop()