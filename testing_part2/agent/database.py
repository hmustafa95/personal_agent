import sqlite3

DB_NAME = "travel.db"


def setup_database():
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS packages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                destination TEXT NOT NULL,
                duration INTEGER NOT NULL,
                price REAL NOT NULL,
                description TEXT
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS destinations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE,
                country TEXT NOT NULL,
                description TEXT
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS preferences (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                key TEXT NOT NULL UNIQUE,
                value TEXT NOT NULL
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS memories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                content TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        count = conn.execute(
            "SELECT COUNT(*) FROM packages"
        ).fetchone()[0]

        if count == 0:
            packages = [
                ("Summer in Greece", "Halkidiki", 7, 650,
                 "Beach holiday with hotel and breakfast"),
                ("City Break", "Rome", 4, 450,
                 "Explore Rome and its historical landmarks"),
                ("Beach Holiday", "Antalya", 7, 800,
                 "All-inclusive resort holiday"),
                ("Weekend Escape", "Bucharest", 3, 250,
                 "Weekend city break"),
                ("Ski Holiday", "Bansko", 5, 550,
                 "Ski resort with accommodation")
            ]

            conn.executemany("""
                INSERT INTO packages
                (name, destination, duration, price, description)
                VALUES (?, ?, ?, ?, ?)
            """, packages)


setup_database()
