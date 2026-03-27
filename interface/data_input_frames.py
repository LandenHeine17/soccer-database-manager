import tkinter as tk
import tkinter.ttk as ttk
from database.fetch_info import *
from tkcalendar import DateEntry


DATABASE = "soccer.db"
POSITIONS = ["Goalkeeper", "Defender", "Midfielder", "Forward"]

def get_all_countries():
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    countries = cursor.execute("SELECT ctry_id, ctry_name FROM tbl_country").fetchall()
    connection.close()
    return countries
"""

"""
class MatchInputFrame(tk.Frame):
    def __init__(self, parent):
        self.INPUT_MATCH_QUERY = "INSERT INTO tbl_match (home_team_id, away_team_id, home_score, away_score, match_date, match_location) VALUES (?, ?, ?, ?, ?, ?)"
        super().__init__(parent)
        
        # wrapper 
        wrapper = tk.Frame(self)
        wrapper.pack(expand=True)

        #big o'l label on top
        tk.Label(wrapper, text="Input Match", font=("Arial", 24)).grid(row=0, column=0, columnspan=2, pady=20)

        # home team
        tk.Label(wrapper, text="Home Team:").grid(row=1, column=0, sticky="ew", pady=(10, 0))
        self.home_combobox = ttk.Combobox(wrapper, values=get_all_teams(), width=25); self.home_combobox.grid(row=2, column=0)
        tk.Label(wrapper, text="Score: ").grid(row=3, column=0, sticky="ew", pady=(10, 0))
        self.home_score_entry = tk.Entry(wrapper, text="Home Score", width=25); self.home_score_entry.grid(row=4, column=0)

        # away team
        tk.Label(wrapper, text="Away Team:").grid(row=1, column=1, sticky="ew", pady=(10, 0))
        self.away_combobox = ttk.Combobox(wrapper, values=get_all_teams(), width=23); self.away_combobox.grid(row=2, column=1)
        tk.Label(wrapper, text="Score: ").grid(row=3, column=1, sticky="ew", pady=(10, 0))
        self.away_score_entry = tk.Entry(wrapper, text="Away Score", width=25); self.away_score_entry.grid(row=4, column=1)


        # match details
        tk.Label(wrapper, text="Match Date:").grid(row=5, column=0, sticky="e", pady=(20, 0))
        self.date_entry = DateEntry(wrapper, width=22, background='darkblue', foreground='white', date_pattern='yyyy-mm-dd'); self.date_entry.grid(row=5, column=1, pady=(20, 0))


        tk.Label(wrapper, text="Match Location:").grid(row=6, column=0, sticky="e")
        self.match_location_entry = tk.Entry(wrapper, text="Match Location", width=25); self.match_location_entry.grid(row=6, column=1)

        # input button
        tk.Button(wrapper, text="Submit Match", command=self.submit_match).grid(row=7, column=0, columnspan=2, pady=20)
    
    def submit_match(self):
        home_team = self.home_combobox.get().split()[0]
        away_team = self.away_combobox.get().split()[0]
        home_score = self.home_score_entry.get()
        away_score = self.away_score_entry.get()
        match_date = self.date_entry.get()
        match_location = self.match_location_entry.get()

        connection = sqlite3.connect(DATABASE)
        cursor = connection.cursor()

        cursor.execute(self.INPUT_MATCH_QUERY, (home_team, away_team, home_score, away_score, match_date, match_location))
        
        connection.commit()
        connection.close()

        print("Match added:", home_team, away_team, home_score, away_score, match_date, match_location)
        print(get_all_matches())
    
    def refresh(self):
        self.home_combobox['values'] = get_all_teams()
        self.away_combobox['values'] = get_all_teams()


class PlayerInputFrame(tk.Frame):
    def __init__(self, parent):
        self.INPUT_PLAYER_QUERY = "INSERT INTO tbl_player (plyr_fname, plyr_lname, plyr_number, plyr_position, ctry_id) VALUES (?, ?, ?, ?, ?)"
        super().__init__(parent)
        
        # wrapper 
        wrapper = tk.Frame(self)
        wrapper.pack(expand=True)

        #big o'l label on top
        tk.Label(wrapper, text="Input Player", font=("Arial", 24)).grid(row=0, column=0, columnspan=2, pady=20)

        # home team
        tk.Label(wrapper, text="First Name:").grid(row=1, column=0, sticky="ew", pady=(10, 0))
        self.first_name_entry = tk.Entry(wrapper, text="First Name", width=25); self.first_name_entry.grid(row=2, column=0)

        tk.Label(wrapper, text="Last Name:").grid(row=1, column=1, sticky="ew", pady=(10, 0))
        self.last_name_entry = tk.Entry(wrapper, text="Last Name", width=25); self.last_name_entry.grid(row=2, column=1)
        
        tk.Label(wrapper, text="Number:").grid(row=3, column=0, sticky="e", pady=(10, 0))
        self.number_entry = tk.Entry(wrapper, text="Number", width=25); self.number_entry.grid(row=3, column=1)

        tk.Label(wrapper, text="Position:").grid(row=4, column=0, sticky="e", pady=(10, 0))
        self.position_combobox = ttk.Combobox(wrapper, values=POSITIONS, width=23, state="readonly"); self.position_combobox.grid(row=4, column=1)

        tk.Label(wrapper, text="Country:").grid(row=5, column=0, sticky="e", pady=(10, 0))
        self.country_combobox = ttk.Combobox(wrapper, values=get_all_countries(), width=23, state="readonly"); self.country_combobox.grid(row=5, column=1)

        # input button
        tk.Button(wrapper, text="Submit Player", command=self.submit_player).grid(row=6, column=0, columnspan=2, pady=20)
    
    def submit_player(self):
        first_name = self.first_name_entry.get()
        last_name = self.last_name_entry.get()
        number = self.number_entry.get()
        position = self.position_combobox.get()
        country_id = self.country_combobox.get().split()[0] 

        connection = sqlite3.connect(DATABASE)
        cursor = connection.cursor()

        cursor.execute(self.INPUT_PLAYER_QUERY, (first_name, last_name, number, position, country_id))
        
        connection.commit()
        connection.close()

        print("Player added:", country_id, first_name, last_name, number, position)
        print(get_all_players()) 
    
    def refresh(self):
        self.country_combobox['values'] = get_all_countries()
        

class CountryInputFrame(tk.Frame):
    def __init__(self, parent):
        self.INPUT_COUNTRY_QUERY = "INSERT INTO tbl_country (ctry_name) VALUES (?)"
        super().__init__(parent)
        
        # wrapper 
        wrapper = tk.Frame(self)
        wrapper.pack(expand=True)

        #big o'l label on top
        tk.Label(wrapper, text="Input Country", font=("Arial", 24)).grid(row=0, column=0, columnspan=2, pady=20)

        # home team
        tk.Label(wrapper, text="Country Name:").grid(row=1, column=0, sticky="e", pady=(10, 0))
        self.country_entry = tk.Entry(wrapper, text="Country Name", width=25); self.country_entry.grid(row=1, column=1)

        # input button
        tk.Button(wrapper, text="Submit Country", command=self.submit_country).grid(row=2, column=0, columnspan=2, pady=20)
    
    def submit_country(self):
        country_name = self.country_entry.get()

        connection = sqlite3.connect(DATABASE)
        cursor = connection.cursor()

        cursor.execute(self.INPUT_COUNTRY_QUERY, (country_name, ))
        
        connection.commit()
        connection.close()

        print("Country added:", country_name)
        print(get_all_countries())    

    def refresh(self):
        pass

class ConnectPlayerTeamFrame(tk.Frame):
    def __init__(self, parent):
        self.INPUT_CONNECTION_QUERY = "INSERT INTO tbl_player_team (plyr_id, team_id) VALUES (?, ?)"
        super().__init__(parent)

        #wrapper
        wrapper = tk.Frame(self)
        wrapper.pack(expand=True)

        # label
        tk.Label(wrapper, text="Player to Team", font=("Arial", 24)).grid(row=0, column=0, columnspan=2, pady=20)

        # player selection
        tk.Label(wrapper, text="Player:").grid(row=1, column=0, sticky="ew")
        self.player_combobox = ttk.Combobox(wrapper, values=get_all_players(), width=23, state="readonly"); self.player_combobox.grid(row=2, column=0)

        # team selection
        tk.Label(wrapper, text="Team:").grid(row=1, column=1, sticky="ew")
        self.team_combobox = ttk.Combobox(wrapper, values=get_all_teams(), width=23, state="readonly"); self.team_combobox.grid(row=2, column=1)

        #input button
        tk.Button(wrapper, text="Submit Team", command=self.submit_connection).grid(row=3, column=0, columnspan=2, pady=20)
    
    def submit_connection(self):
        player_id = self.player_combobox.get().split()[0]
        team_id = self.team_combobox.get().split()[0]

        connection = sqlite3.connect(DATABASE)
        cursor = connection.cursor()

        cursor.execute(self.INPUT_CONNECTION_QUERY, (player_id, team_id))
        
        connection.commit()
        connection.close()

        print("Player-Team Connection added:", player_id, team_id)
        print(get_all_player_teams())
    
    def refresh(self):
        self.player_combobox['values'] = get_all_players()
        self.team_combobox['values'] = get_all_teams()



class TeamInputFrame(tk.Frame):
    def __init__(self, parent):
        self.INPUT_TEAM_QUERY = "INSERT INTO tbl_team (team_name, team_city, ctry_id) VALUES (?, ?, ?)"
        super().__init__(parent)
        
        # wrapper 
        wrapper = tk.Frame(self)
        wrapper.pack(expand=True)

        #big o'l label on top
        tk.Label(wrapper, text="Input Team", font=("Arial", 24)).grid(row=0, column=0, columnspan=2, pady=20)

        # home team
        tk.Label(wrapper, text="Team Name:").grid(row=1, column=0, sticky="ew", pady=(10, 0))
        self.team_name_entry = tk.Entry(wrapper, text="Team Name", width=25); self.team_name_entry.grid(row=1, column=1)

        tk.Label(wrapper, text="Team City:").grid(row=2, column=0, sticky="ew", pady=(10, 0))
        self.team_city_entry = tk.Entry(wrapper, text="Team City", width=25); self.team_city_entry.grid(row=2, column=1)

        
        tk.Label(wrapper, text="Team Country:").grid(row=3, column=0, sticky="ew", pady=(10, 0))
        self.team_country_combobox = ttk.Combobox(wrapper, values=get_all_countries(), width=25, state="readonly"); self.team_country_combobox.grid(row=3, column=1)

        # input button
        tk.Button(wrapper, text="Submit Team", command=self.submit_team).grid(row=4, column=0, columnspan=2, pady=20)

    def submit_team(self):
        team_name = self.team_name_entry.get()
        team_city = self.team_city_entry.get()
        team_country = self.team_country_combobox.get().split()[0]

        connection = sqlite3.connect(DATABASE)
        cursor = connection.cursor()

        cursor.execute(self.INPUT_TEAM_QUERY, (team_name, team_city, team_country,  ))
        
        connection.commit()
        connection.close()

        print("Team added:", team_name, team_city, team_country)
        print(get_all_teams())
        
    def refresh(self):
        self.team_country_combobox['values'] = get_all_countries()

class PlayerMatchInputFrame(tk.Frame):
    def __init__(self, parent):
        self.INPUT_PLAYER_STATS_QUERY = "INSERT INTO tbl_player_match (match_id, plyr_id, plyr_goals, plyr_assists, plyr_minutes, plyr_yellow_cards) VALUES (?, ?, ?, ?, ?, ?)"
        super().__init__(parent)
        
        # wrapper 
        wrapper = tk.Frame(self)
        wrapper.pack(expand=True)

        #big o'l label on top
        tk.Label(wrapper, text="Player Match Stats", font=("Arial", 24)).grid(row=0, column=0, columnspan=2, pady=20)

        # match selection
        tk.Label(wrapper, text="Match:").grid(row=1, column=0, sticky="ew")
        self.match_combobox =ttk.Combobox(wrapper, values=get_all_matches(), width=23, state="readonly"); self.match_combobox.grid(row=2, column=0)

        # player selection
        tk.Label(wrapper, text="Player:").grid(row=1, column=1, sticky="ew")
        self.player_combobox = ttk.Combobox(wrapper, values=get_all_players(), width=23, state="readonly"); self.player_combobox.grid(row=2, column=1)

        # goals
        tk.Label(wrapper, text="Goals:").grid(row=3, column=0, sticky="e", pady=(20, 0))
        self.goals_entry = tk.Entry(wrapper, width=25); self.goals_entry.grid(row=3, column=1, pady=(20, 0))

        # assists
        tk.Label(wrapper, text="Assists:").grid(row=4, column=0, sticky="e")
        self.assists_entry = tk.Entry(wrapper, width=25); self.assists_entry.grid(row=4, column=1)

        # minutes
        tk.Label(wrapper, text="Minutes Played:").grid(row=5, column=0, sticky="e")
        self.minutes_entry = tk.Entry(wrapper, width=25); self.minutes_entry.grid(row=5, column=1)

        # yellow cards
        tk.Label(wrapper, text="Yellow Cards:").grid(row=6, column=0, sticky="e")
        self.yellow_cards_entry = tk.Entry(wrapper, width=25); self.yellow_cards_entry.grid(row=6, column=1)

        # submit button
        tk.Button(wrapper, text="Submit Player Stats", command=self.submit_player_stats).grid(row=7, column=0, columnspan=2, pady=20)
    
    def submit_player_stats(self):
        match_id = self.match_combobox.get().split()[0]
        player_id = self.player_combobox.get().split()[0]
        goals = self.goals_entry.get()
        assists = self.assists_entry.get()
        minutes = self.minutes_entry.get()
        yellow_cards = self.yellow_cards_entry.get()

        connection = sqlite3.connect(DATABASE)
        cursor = connection.cursor()

        cursor.execute(self.INPUT_PLAYER_STATS_QUERY, (match_id, player_id, goals, assists, minutes, yellow_cards))
        
        connection.commit()
        connection.close()

        print("Player stats added:", match_id, player_id, goals, assists, minutes, yellow_cards)
    
    def refresh(self):
        self.match_combobox['values'] = get_all_matches()
        self.player_combobox['values'] = get_all_players()
        
