import sqlite3

DATABASE = "soccer.db"

def delete_player(player_id):
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()
    
    name = cursor.execute("Select plyr_fname || ' ' || plyr_lname FROM tbl_player WHERE plyr_id = ?", (player_id,)).fetchone()[0]
    print(f"Deleting player: {name}")
    cursor.execute("DELETE FROM tbl_player WHERE plyr_id = ?", (player_id,))

    connection.commit()
    connection.close()