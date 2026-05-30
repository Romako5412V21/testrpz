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
    choise = input(" choise ection 1-7: ")
    if choise == "1":
        name = input("add name")
        age = int(input("add age"))
        major = input("add major")
        cursor.execute("""INSERT INTO student(name,age,major) VELUES(?,?,?)""",(name,age,major))
        conn.commit()
    elif choise == "2":
        major_name = input("add major_name")
        instruktor = input("add instruktor")
        cursor.execute("""INSERT INTO curse(curse name,instruktor) VELUES(?,?)""",(major_name,instruktor))
        conn.commit()
    elif choise == "3":
        cursor.execute("""SELECT * FROM student""")
        student = cursor.fetchall()
        if not student:
            print("Студентів немає")
        
        else:
            for st in student :
                print(f"id: {st[0]},name: {st[1]},age: {st[2]},major: {st[3]}")

    elif choise == "4":
        cursor.execute("""SELECT * FROM curses""")
        curses = cursor.fetchall()
        if not curses:
            print("Курсів немає")
        
        else:
            for cr in cursor :
                print(f"id: {cr[0]},major_name: {cr[1]},instruktor: {cr[2]}")
    
    elif choise == "5":
        student_id = int(input("add student id"))
        curse_id = int(input("add major id "))
        cursor.execute("""INSERT INTO student_curses(student_id,curse_id)VALUES(student_id,curse_id)""")
        conn.commit()

    elif choise == "6":
        curse_id = int(input("add mojor id "))
        cursor.execute("""SELECT students.id,students.name,students.age,students.majer
                       FROM students,student_curses
                       WHERE student.id = student_curses.student_id
                       AND student_curses.curse_id = ?""",{curse_id})
        student_on_curse = cursor.fetchall()
        if not student_on_curse :
            print("НА курсі нема студенів !!!")
        else:
            for st in student_on_curse:
                print(f"id: {st[0]},name: {st[1]},age: {st[2]},major: {st[3]}")
    elif choise == "6":
        break

conn.close()
