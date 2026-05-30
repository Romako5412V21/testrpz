import _sqlite3
conn = _sqlite3.connect("liceum.db")
cursor = conn.cursor()
cursor.execute("""CREATE TABLE IS NOT EXISTS students(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER,
    major TEXT)""")
cursor.execute("""CREATE TABLE IS NOT EXISTS curse(
    curse id INTEGER PRIMARY KEY AUTOINCREMENT,
    curse name TEXT,
    instruktor TEXT)""")
cursor.execute("""CREATE TABLE IS NOT EXISTS students_curses(
    student id INTEGER,
    curse id INTEGER,
    FOREIGN KEY (student_id ) REFERENCES students(id),
    FOREIGN KEY (curse_id ) REFERENCES curse(id).
    PRIMERY KEY (stident_id, curse_id))""")


while True:
    print("1.add new student")
    print("2.add new curse")
    print("3.show list student ")
    print("4.show list curse")
    print("5.reg student")
    print("6.show student on curse")
    print("exit")