import sqlite3

DATABASE = "soccer.db"

def get_all_players():
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    players = cursor.execute("SELECT plyr_id, plyr_fname, plyr_lname, plyr_number, plyr_position, ctry_id FROM tbl_player").fetchall()
    connection.close()
    return players

def get_player_by_id(player_id):
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    player = cursor.execute("SELECT plyr_fname || ' ' || plyr_lname FROM tbl_player WHERE plyr_id = ?", (player_id,)).fetchone()
    connection.close()
    return player

def get_all_teams():
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    teams = cursor.execute("SELECT team_id, team_name, team_city, ctry_id FROM tbl_team").fetchall()
    connection.close()
    return teams

def get_all_countries():
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    countries = cursor.execute("SELECT ctry_id, ctry_name, ctry_continent FROM tbl_country").fetchall()
    connection.close()
    return countries

def get_all_matches():
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    matches = cursor.execute("SELECT match_id, match_date, match_location, home_team_id, home_score, away_team_id, away_score FROM tbl_match ORDER BY match_date").fetchall()
    connection.close()
    return matches

def get_all_stats():
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    stats = cursor.execute("SELECT stat_id, match_id, plyr_id, goals, assists, minutes_played, yellow_cards FROM tbl_player_match").fetchall()
    connection.close()
    return stats

def get_all_player_teams():
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()
    
    player_teams = cursor.execute("SELECT plyr_id, team_id FROM tbl_player_team").fetchall()
    connection.close()
    return player_teams

def show_player_teams(player_id):
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()
    
    teams = cursor.execute("""
                           SELECT t.team_id, t.team_name
                           FROM tbl_team t
                           JOIN tbl_player_team pt ON t.team_id = pt.team_id
                           WHERE pt.plyr_id = ?
                           """, (player_id,)).fetchall()
    connection.close()
    return teams


def show_player_matches_info(player_id):
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()
    
    matches = cursor.execute("""
                             SELECT m.match_id, m.match_date, m.match_location,
                                    m.home_team_id, m.away_team_id, ps.plyr_goals,
                                    ps.plyr_assists, ps.plyr_minutes, ps.plyr_yellow_cards
                             FROM tbl_match m
                             JOIN tbl_player_match ps ON m.match_id = ps.match_id
                             WHERE ps.plyr_id = ?
                             """, (player_id,)).fetchall()
    connection.close()
    return matches