import tkinter as tk
import tkinter.ttk as ttk
from database.fetch_info import *
from database.delete_info import *

class MatchShowFrame(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

        # wrapper
        self.wrapper = tk.Frame(self); self.wrapper.pack(expand=True)

        #title
        tk.Label(self.wrapper, text="Match Stats", font=("Arial", 24)).pack()

        columns = ["ID", "Date", "Location", "Home Team", "Home Score", "Away Team", "Away Score"]
        self.table = ttk.Treeview(self.wrapper, columns=columns, show="headings"); self.table.pack(fill="both", expand=True)
        column_widths = {
            "ID": 15,
            "Date": 100,
            "Location": 120,
            "Home Team": 90,
            "Home Score": 90,
            "Away Team": 90,
            "Away Score": 90
        }

        for col in columns:
            self.table.heading(col, text=col)
            self.table.column(col, width=column_widths[col])
        
        match_info = get_all_matches()
        
        for row in match_info:
            self.table.insert("", "end", values=row)


class PlayerShowFrame(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        
        # wrapper
        self.wrapper = tk.Frame(self); self.wrapper.pack(expand=True)

        #title
        tk.Label(self.wrapper, text="Player Stats", font=("Arial", 24)).pack()

        columns = ["ID", "First Name", "Last Name", "Number", "Position", "Country"]
        self.table = ttk.Treeview(self.wrapper, columns=columns, show="headings"); self.table.pack(fill="both", expand=True)

        for col in columns:
            self.table.heading(col, text=col)
            self.table.column(col, width=150)

        for player_id, fname, lname, number, position, country_id in get_all_players():
            self.table.insert("", "end", values=(player_id, fname, lname, number, position, country_id))
        
        self.table.bind("<<TreeviewSelect>>", self.on_player_select)

        self.details = tk.Frame(self.wrapper)
        self.details.pack(fill="both", expand=True, anchor="center")
        
    def on_player_select(self, event):
        selected = self.table.selection()
        if not selected:
            return
        
        values = self.table.item(selected[0], "values")
        player_id = values[0]
        player_name = get_player_by_id(player_id)[0]

        # clear old details
        for widget in self.details.winfo_children():
            widget.destroy()
        
        #title
        tk.Label(self.details, text=player_name, font=("Arial", 24)).grid(row=0, column=0, columnspan=2, sticky="sew")

        # teams that the player is on
        team_columns = ["ID", "Team Name"]
        team_table = ttk.Treeview(self.details, columns=team_columns, show="headings"); team_table.grid(row=1, column=0, sticky="nsew")

        team_column_widths = {"ID": 15, "Team Name": 150}

        for col in team_columns:
            team_table.heading(col, text=col)
            team_table.column(col, width=team_column_widths[col])

        for team_id, team_name in show_player_teams(player_id):
            team_table.insert("", "end", values=(team_id, team_name))
        
        # matches that the player has played in
        match_columns = ["ID", "Date", "Location", "Home", "Away", "Goals", "Assists", "Minutes", "Yellows"]
        match_table = ttk.Treeview(self.details, columns=match_columns, show="headings"); match_table.grid(row=1, column=1, sticky="nsew")

        match_column_widths = {
            "ID": 15,
            "Date": 100,
            "Location": 150,
            "Home": 45,
            "Away": 45,
            "Goals": 60,
            "Assists": 60,
            "Minutes": 60,
            "Yellows": 55
            }

        for col in match_columns:
            match_table.heading(col, text=col)
            match_table.column(col, width=match_column_widths[col])
        
        match_info = show_player_matches_info(player_id)
        print(match_info)
        
        for row in match_info:
            match_table.insert("", "end", values=row)

        player_delete = tk.Button(self.details, text="Delete Player", command=lambda: self.delete_player(player_id)); player_delete.grid(row=1, column=2, sticky="e")

    def delete_player(self, player_id):
        delete_player(player_id)
        self.table.delete(self.table.selection()[0])
        for widget in self.details.winfo_children():
            widget.destroy()

class CountryShowFrame(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

        #wrapper
        wrapper = tk.Frame(self)
        wrapper.pack(expand=True)

        #title
        tk.Label(wrapper, text="Country Stats", font=("Arial", 24)).pack()

        columns = ["ID", "Country", "Continent"]
        table = ttk.Treeview(wrapper, columns=columns, show="headings")
        table.pack(fill="both", expand=True)

        for col in columns:
            table.heading(col, text=col)
            table.column(col, width=150)

        for country_id, name, continent in get_all_countries():
            table.insert("", "end", values=(country_id, name, continent))

class TeamShowFrame(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        
        #wrapper
        wrapper = tk.Frame(self)
        wrapper.pack(expand=True)

        #title
        tk.Label(wrapper, text="Team Stats", font=("Arial", 24)).pack()

        columns = ["ID", "Team", "City", "Host Country"]
        table = ttk.Treeview(wrapper, columns=columns, show="headings")
        table.pack(fill="both", expand=True)

        for col in columns:
            table.heading(col, text=col)
            table.column(col, width=150)

        for team_id, name, city, country_id in get_all_teams():
            table.insert("", "end", values=(team_id, name, city, country_id))
