import tkinter as tk
import tkinter.ttk as ttk
from interface.tabs import MenuTab, DataInputTab, StatsTab

class SoccerApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Soccer Database")
        self.geometry("1080x720")

        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True)

        self.create_tabs()
    
    def create_tabs(self):
        self.menu_tab = MenuTab(self.notebook)
        self.match_tab = DataInputTab(self.notebook)
        self.stats_tab = StatsTab(self.notebook)

        # Add frames to notebook
        self.notebook.add(self.menu_tab, text="Menu")
        self.notebook.add(self.match_tab, text="Input Data")
        self.notebook.add(self.stats_tab, text="View Stats")

if __name__ == "__main__":
    app = SoccerApp()
    app.mainloop()