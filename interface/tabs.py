import tkinter as tk
from interface.data_input_frames import *
from interface.data_visualization_frames import *

class MenuTab(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

        tk.Label(self, text="Main Menu", font=("Arial", 24)).pack(pady=20)

class DataInputTab(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

        # create content
        self.content = tk.Frame(self)
        self.content.pack(expand=True)

        # create menu
        menu = tk.Frame(self)
        menu.pack(side="left", padx=10, pady=10)

        tk.Button(menu, text="Add Player", command=self.input_player).pack(fill="x", pady=5)
        tk.Button(menu, text="Add Country", command=self.input_country).pack(fill="x", pady=5)
        tk.Button(menu, text="Add Team", command=self.input_team).pack(fill="x", pady=5)
        tk.Button(menu, text="Add Match", command=self.input_match).pack(fill="x", pady=5)
        tk.Button(menu, text="Add Match Player Stats", command=self.input_match_player).pack(fill="x", pady=5)
        tk.Button(menu, text="Connect Player to Team", command=self.input_player_team).pack(fill="x", pady=5)

        # create frames for each input
        self.match_frame = MatchInputFrame(self.content)
        self.player_frame = PlayerInputFrame(self.content)
        self.country_frame = CountryInputFrame(self.content)
        self.team_frame = TeamInputFrame(self.content)
        self.match_player_frame = PlayerMatchInputFrame(self.content)
        self.player_team_frame = ConnectPlayerTeamFrame(self.content)

    def clear_content(self):
        for widget in self.content.winfo_children():
            widget.pack_forget()
    
    def input_match(self):
        self.match_frame.refresh()
        self.clear_content()
        self.match_frame.pack(fill="both", expand=True)
    
    def input_player(self):
        self.player_frame.refresh()
        self.clear_content()
        self.player_frame.pack(fill="both", expand=True)

    def input_country(self):
        self.country_frame.refresh()
        self.clear_content()
        self.country_frame.pack(fill="both", expand=True)

    def input_team(self):
        self.team_frame.refresh()
        self.clear_content()
        self.team_frame.pack(fill="both", expand=True)  
    
    def input_match_player(self):
        self.match_player_frame.refresh()
        self.clear_content()
        self.match_player_frame.pack(fill="both", expand=True)
    
    def input_player_team(self):
        self.player_team_frame.refresh()
        self.clear_content()
        self.player_team_frame.pack(fill="both", expand=True)

class StatsTab(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

        # create content
        self.content = tk.Frame(self)
        self.content.pack(expand=True)

        # create menu
        menu = tk.Frame(self)
        menu.pack(side="left", padx=10, pady=10)

        tk.Button(menu, text="Countries", command=self.show_countries).pack(fill="x", pady=5)
        tk.Button(menu, text="Players", command=self.show_players).pack(fill="x", pady=5)
        tk.Button(menu, text="Teams", command=self.show_teams).pack(fill="x", pady=5)
        tk.Button(menu, text="Matches", command=self.show_matches).pack(fill="x", pady=5)

        # create frames for each input
        self.match_frame = MatchShowFrame(self.content)
        self.player_frame = PlayerShowFrame(self.content)
        self.country_frame = CountryShowFrame(self.content)
        self.team_frame = TeamShowFrame(self.content)
    
    
    def clear_content(self):
        for widget in self.content.winfo_children():
            widget.pack_forget()
    
    def show_countries(self):
        self.clear_content()
        self.country_frame.pack(fill="both", expand=True)
    
    def show_players(self):
        self.clear_content()
        self.player_frame.pack(fill="both", expand=True)
    
    def show_teams(self):
        self.clear_content()
        self.team_frame.pack(fill="both", expand=True)
    
    def show_matches(self):
        self.clear_content()
        self.match_frame.pack(fill="both", expand=True)