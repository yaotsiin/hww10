import sqlite3

connection = sqlite3.connect("AnimalKingdom.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS Animals (
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    "Назва звіра" TEXT NOT NULL,
    "Тип звіра" TEXT NOT NULL
)
""")

animals = [
    ("Лев", "Ссавець"),
    ("Крокодил", "Плазун"),
    ("Орел", "Птах"),
    ("Морська черепаха", "Плазун"),
    ("Мавпа", "Ссавець")
]

cursor.executemany("""
INSERT INTO Animals ("Назва звіра", "Тип звіра")
VALUES (?, ?)
""", animals)

cursor.execute("""
UPDATE Animals
SET "Назва звіра" = 'Сокіл'
WHERE "Назва звіра" = 'Орел'
""")

connection.commit()

print("Звірі типу Ссавець:")

cursor.execute("""
SELECT * FROM Animals
WHERE "Тип звіра" = 'Ссавець'
""")

for animal in cursor.fetchall():
    print(animal)

print("\nУсі записи таблиці Animals:")

cursor.execute("SELECT * FROM Animals")

for animal in cursor.fetchall():
    print(animal)

connection.close()
