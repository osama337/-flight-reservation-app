import sqlite3

db = sqlite3.connect("flights.db")
cr = db.cursor()
db.execute('''CREATE TABLE IF NOT EXISTS reservation (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    destination TEXT,
    date TEXT,
    flight_no TEXT,
    departure TEXT,
    Seat_no INTEGER
)''')
db.commit()
db.close()


