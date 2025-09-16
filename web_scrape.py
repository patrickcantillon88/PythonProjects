import requests
from bs4 import BeautifulSoup
import tkinter as tk
from tkinter import scrolledtext, ttk

def scrape_website():
    # Specify the URL of the webpage you want to scrape
    url = 'https://en.wikipedia.org/wiki/IBM'
    
    # Send an HTTP GET request to the webpage
    response = requests.get(url)
    
    # Store the HTML content in a variable
    html_content = response.text
    
    # Create a BeautifulSoup object to parse the HTML
    soup = BeautifulSoup(html_content, 'html.parser')
    
    # Extract the title
    title = soup.find('title').get_text()
    
    # Extract the main content paragraphs
    paragraphs = soup.find_all('p')
    content_text = ""
    for i, p in enumerate(paragraphs[:5]):  # First 5 paragraphs
        text = p.get_text().strip()
        if text:  # Only include non-empty paragraphs
            content_text += f"Paragraph {i+1}:\n{text}\n\n"
    
    # Extract headers
    headers = soup.find_all(['h1', 'h2', 'h3'])
    headers_text = ""
    for header in headers[:10]:  # First 10 headers
        text = header.get_text().strip()
        if text:
            headers_text += f"• {text}\n"
    
    return title, content_text, headers_text

def update_display():
    try:
        title, content, headers = scrape_website()
        
        # Update title
        title_label.config(text=title)
        
        # Update content
        content_text.delete(1.0, tk.END)
        content_text.insert(tk.END, content)
        
        # Update headers
        headers_text.delete(1.0, tk.END)
        headers_text.insert(tk.END, headers)
        
        status_label.config(text="✓ Content loaded successfully", fg="green")
    except Exception as e:
        status_label.config(text=f"✗ Error: {str(e)}", fg="red")

# Create the main window
root = tk.Tk()
root.title("Web Scraper GUI")
root.geometry("800x600")

# Title section
title_frame = tk.Frame(root)
title_frame.pack(fill="x", padx=10, pady=5)

tk.Label(title_frame, text="Page Title:", font=("Arial", 12, "bold")).pack(anchor="w")
title_label = tk.Label(title_frame, text="", font=("Arial", 11), wraplength=750, justify="left")
title_label.pack(anchor="w", pady=(0, 10))

# Create notebook for tabs
notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True, padx=10, pady=5)

# Content tab
content_frame = tk.Frame(notebook)
notebook.add(content_frame, text="Content")

tk.Label(content_frame, text="Main Content:", font=("Arial", 12, "bold")).pack(anchor="w", padx=5, pady=5)
content_text = scrolledtext.ScrolledText(content_frame, wrap=tk.WORD, height=20)
content_text.pack(fill="both", expand=True, padx=5, pady=5)

# Headers tab
headers_frame = tk.Frame(notebook)
notebook.add(headers_frame, text="Headers")

tk.Label(headers_frame, text="Page Headers:", font=("Arial", 12, "bold")).pack(anchor="w", padx=5, pady=5)
headers_text = scrolledtext.ScrolledText(headers_frame, wrap=tk.WORD, height=20)
headers_text.pack(fill="both", expand=True, padx=5, pady=5)

# Control buttons
button_frame = tk.Frame(root)
button_frame.pack(fill="x", padx=10, pady=5)

refresh_button = tk.Button(button_frame, text="Refresh Content", command=update_display, 
                          bg="#4CAF50", fg="white", font=("Arial", 10, "bold"))
refresh_button.pack(side="left")

status_label = tk.Label(button_frame, text="Click 'Refresh Content' to load data", fg="blue")
status_label.pack(side="right")

# Load initial content
update_display()

# Start the GUI
root.mainloop()

