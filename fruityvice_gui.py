import tkinter as tk
from tkinter import ttk, messagebox
import requests
import json
import threading

class FruityviceGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Fruityvice - Fruit Nutrition Database")
        self.root.geometry("1000x700")
        
        # Store fruit data
        self.fruit_data = []
        self.filtered_data = []
        
        # Create main frame
        main_frame = ttk.Frame(root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Title
        title_label = ttk.Label(main_frame, text="🍎 Fruit Nutrition Database", font=("Arial", 16, "bold"))
        title_label.pack(pady=(0, 10))
        
        # Control frame
        control_frame = ttk.Frame(main_frame)
        control_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Load data button
        self.load_btn = ttk.Button(control_frame, text="Load Fruit Data", command=self.load_data)
        self.load_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        # Search frame
        search_frame = ttk.Frame(control_frame)
        search_frame.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        ttk.Label(search_frame, text="Search:").pack(side=tk.LEFT, padx=(0, 5))
        self.search_var = tk.StringVar()
        self.search_var.trace_add('write', self.filter_data)
        search_entry = ttk.Entry(search_frame, textvariable=self.search_var, width=20)
        search_entry.pack(side=tk.LEFT, padx=(0, 10))
        
        # Clear search button
        clear_btn = ttk.Button(search_frame, text="Clear", command=self.clear_search)
        clear_btn.pack(side=tk.LEFT)
        
        # Create treeview for fruit list
        tree_frame = ttk.Frame(main_frame)
        tree_frame.pack(fill=tk.BOTH, expand=True)
        
        # Treeview with scrollbar
        self.tree = ttk.Treeview(tree_frame, columns=("name", "family", "genus", "order"), show="headings", height=15)
        
        # Define headings
        self.tree.heading("name", text="Name")
        self.tree.heading("family", text="Family")
        self.tree.heading("genus", text="Genus")
        self.tree.heading("order", text="Order")
        
        # Configure column widths
        self.tree.column("name", width=150)
        self.tree.column("family", width=150)
        self.tree.column("genus", width=150)
        self.tree.column("order", width=150)
        
        # Scrollbar for treeview
        tree_scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=tree_scrollbar.set)
        
        self.tree.pack(side="left", fill="both", expand=True)
        tree_scrollbar.pack(side="right", fill="y")
        
        # Bind selection event
        self.tree.bind("<<TreeviewSelect>>", self.on_fruit_select)
        
        # Details frame
        details_frame = ttk.LabelFrame(main_frame, text="Nutrition Information", padding=10)
        details_frame.pack(fill=tk.X, pady=(10, 0))
        
        # Create nutrition display
        self.nutrition_frame = ttk.Frame(details_frame)
        self.nutrition_frame.pack(fill=tk.X)
        
        # Status bar
        self.status_var = tk.StringVar()
        self.status_var.set("Click 'Load Fruit Data' to begin")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, relief=tk.SUNKEN)
        status_bar.pack(fill=tk.X, pady=(5, 0))
        
    def load_data(self):
        """Load fruit data from API in a separate thread"""
        self.load_btn.config(state="disabled", text="Loading...")
        self.status_var.set("Loading fruit data from API...")
        
        def fetch_data():
            try:
                response = requests.get("https://web.archive.org/web/20240929211114/https://fruityvice.com/api/fruit/all", timeout=10)
                response.raise_for_status()
                data = response.json()
                
                # Update UI in main thread
                self.root.after(0, lambda: self.process_data(data))
                
            except requests.exceptions.RequestException as e:
                self.root.after(0, lambda: self.show_error(f"Failed to load data: {str(e)}"))
            except json.JSONDecodeError as e:
                self.root.after(0, lambda: self.show_error(f"Failed to parse data: {str(e)}"))
        
        threading.Thread(target=fetch_data, daemon=True).start()
    
    def process_data(self, data):
        """Process the loaded fruit data"""
        self.fruit_data = data
        self.filtered_data = data.copy()
        self.populate_tree()
        
        self.load_btn.config(state="normal", text="Reload Data")
        self.status_var.set(f"Loaded {len(self.fruit_data)} fruits")
    
    def show_error(self, message):
        """Show error message"""
        messagebox.showerror("Error", message)
        self.load_btn.config(state="normal", text="Load Fruit Data")
        self.status_var.set("Error loading data")
    
    def populate_tree(self):
        """Populate the treeview with fruit data"""
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Add fruits to tree
        for fruit in self.filtered_data:
            self.tree.insert("", "end", values=(
                fruit.get("name", ""),
                fruit.get("family", ""),
                fruit.get("genus", ""),
                fruit.get("order", "")
            ), tags=(fruit.get("id", ""),))
    
    def filter_data(self, *_):
        """Filter fruits based on search term"""
        search_term = self.search_var.get().lower()
        
        if not search_term:
            self.filtered_data = self.fruit_data.copy()
        else:
            self.filtered_data = [
                fruit for fruit in self.fruit_data
                if search_term in fruit.get("name", "").lower() or
                   search_term in fruit.get("family", "").lower() or
                   search_term in fruit.get("genus", "").lower()
            ]
        
        self.populate_tree()
        self.status_var.set(f"Showing {len(self.filtered_data)} of {len(self.fruit_data)} fruits")
    
    def clear_search(self):
        """Clear the search field"""
        self.search_var.set("")
    
    def on_fruit_select(self, _):
        """Handle fruit selection in the tree"""
        selection = self.tree.selection()
        if not selection:
            return
        
        # Get selected fruit data
        item = self.tree.item(selection[0])
        fruit_name = item['values'][0]
        
        # Find the full fruit data
        selected_fruit = None
        for fruit in self.filtered_data:
            if fruit.get("name") == fruit_name:
                selected_fruit = fruit
                break
        
        if selected_fruit:
            self.display_nutrition(selected_fruit)
    
    def display_nutrition(self, fruit):
        """Display nutrition information for selected fruit"""
        # Clear previous nutrition display
        for widget in self.nutrition_frame.winfo_children():
            widget.destroy()
        
        # Fruit name
        name_label = ttk.Label(self.nutrition_frame, text=fruit.get("name", ""), font=("Arial", 14, "bold"))
        name_label.pack(anchor="w", pady=(0, 10))
        
        # Nutrition data
        nutritions = fruit.get("nutritions", {})
        
        if nutritions:
            # Create grid for nutrition info
            nutrition_grid = ttk.Frame(self.nutrition_frame)
            nutrition_grid.pack(fill=tk.X)
            
            row = 0
            col = 0
            max_cols = 3
            
            nutrition_items = [
                ("Calories", nutritions.get("calories", "N/A")),
                ("Fat", f"{nutritions.get('fat', 'N/A')}g"),
                ("Sugar", f"{nutritions.get('sugar', 'N/A')}g"),
                ("Carbohydrates", f"{nutritions.get('carbohydrates', 'N/A')}g"),
                ("Protein", f"{nutritions.get('protein', 'N/A')}g")
            ]
            
            for label, value in nutrition_items:
                frame = ttk.Frame(nutrition_grid)
                frame.grid(row=row, column=col, padx=10, pady=5, sticky="w")
                
                ttk.Label(frame, text=f"{label}:", font=("Arial", 10, "bold")).pack(anchor="w")
                ttk.Label(frame, text=str(value)).pack(anchor="w")
                
                col += 1
                if col >= max_cols:
                    col = 0
                    row += 1
        else:
            ttk.Label(self.nutrition_frame, text="No nutrition data available").pack(anchor="w")

if __name__ == "__main__":
    root = tk.Tk()
    app = FruityviceGUI(root)
    root.mainloop()