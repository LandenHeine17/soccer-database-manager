import sqlite3
import datetime

# initialize connection to database
conn = sqlite3.connect('soccer.db')
cursor = conn.cursor()

def create_tables():
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tbl_country (
            ctry_id INTEGER PRIMARY KEY,
                   
            ctry_name TEXT NOT NULL,
            ctry_continent TEXT
        );
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tbl_team (
            team_id         INTEGER PRIMARY KEY,
                   
            team_name       TEXT NOT NULL,
            team_city       TEXT,
            ctry_id         INTEGER,
                   
            CONSTRAINT fk_team_country
                FOREIGN KEY (ctry_id)
                REFERENCES tbl_country(ctry_id)
                ON DELETE SET NULL
        );
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tbl_player (
            plyr_id INTEGER PRIMARY KEY,
                   
            plyr_fname TEXT NOT NULL,
            plyr_lname TEXT NOT NULL,
            plyr_number INTEGER,
            plyr_position TEXT,
            ctry_id INTEGER,
                   
            CONSTRAINT fk_player_country
                FOREIGN KEY (ctry_id)
                REFERENCES tbl_country(ctry_id)
                ON DELETE SET NULL
        );
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tbl_player_team (
            plyr_id INTEGER,
            team_id INTEGER,
                   
            PRIMARY KEY (plyr_id, team_id),

            CONSTRAINT fk_pt_player
                FOREIGN KEY (plyr_id)
                REFERENCES tbl_player(plyr_id)
                ON DELETE CASCADE,

            CONSTRAINT fk_pt_team
                FOREIGN KEY (team_id)
                REFERENCES tbl_team(team_id)
                ON DELETE CASCADE
        );
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tbl_match (
            match_id            INTEGER PRIMARY KEY,
                   
            match_date          TEXT NOT NULL,
            home_score          INTEGER,
            away_score          INTEGER,
            match_location      TEXT,
            home_team_id        INTEGER,
            away_team_id        INTEGER,

            CONSTRAINT fk_match_home
                FOREIGN KEY (home_team_id)
                REFERENCES tbl_team(team_id)
                ON DELETE CASCADE,

            CONSTRAINT fk_match_away
                FOREIGN KEY (away_team_id)
                REFERENCES tbl_team(team_id)
                ON DELETE CASCADE
        );
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tbl_player_match (
            stat_id INTEGER PRIMARY KEY,
                   
            plyr_goals INTEGER,
            plyr_assists INTEGER,
            plyr_minutes REAL,
            plyr_yellow_cards INTEGER,
            plyr_id INTEGER,
            match_id INTEGER,

            CONSTRAINT fk_stats_player
                FOREIGN KEY (plyr_id)
                REFERENCES tbl_player(plyr_id)
                ON DELETE CASCADE,

            CONSTRAINT fk_stats_match
                FOREIGN KEY (match_id)
                REFERENCES tbl_match(match_id)
                ON DELETE CASCADE
    );
    """)

    conn.commit()
    print("It worked")

def main():
    create_tables()

if __name__ == "__main__":
    main()