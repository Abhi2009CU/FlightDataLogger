
import sqlite3

def create_tables() -> None:
    with sqlite3.connect("FlightData.db") as conn:
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS Flights (
                id INTEGER PRIMARY KEY AUTOINCREMENT
            )
        ''')
        conn.commit()

def new_flight() -> None:
    with sqlite3.connect("FlightData.db") as conn:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO Flights DEFAULT VALUES")
        flight_num = cursor.lastrowid
        cursor.execute(f'''
                CREATE TABLE Flight{flight_num}  (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    angle NUMERIC NOT NULL,
                    efficiency NUMERIC NOT NULL,
                    speed NUMERIC NOT NULL,
                    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            ''')
        conn.commit()
        return flight_num


def entry(angle: float, efficiency: float, speed: float) -> None:
    """
    :parameter angle: Angle of attack in any degrees
    :parameter efficiency: Lift-to-drag ratio
    :parameter speed: Airspeed
    """

    with sqlite3.connect("FlightData.db") as conn:
        cursor = conn.cursor()

        cursor.execute("SELECT MAX(id) FROM Flights")
        flight_num = cursor.fetchone()[0]

        cursor.execute(f'''
                INSERT INTO Flight{flight_num} (angle, efficiency, speed)
                VALUES (?, ?, ?)
            ''', (angle, efficiency, speed)
                       )

        conn.commit()

create_tables()