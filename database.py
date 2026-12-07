
import sqlite3

class Database:
    def __init__(self,db_name="human.db"):
        self.db_name=db_name
        self.connection=None

    def connect(self):
        self.connection=sqlite3.connect(self.db_name)
        return self.connection

    def create_tabel_1 (self):
        quary="""
        CREATE TABLE IF NOT EXISTS humans(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        first_name TEXT NOT NULL,
        last_name TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE,
        relation TEXT CHECK(relation IN ('family', 'friend', 'other')),
        avatar TEXT
)
"""
        with self.connection:
             self.connection.execute(quary)


    def create_tabel_2(self):
        quary="""
        CREATE TABLE IF NOT EXISTS phone_number(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        human_id INTEGER NOT NULL,
        number TEXT,
        type TEXT CHECK(type IN ('mobile','home','work')),
        FOREIGN KEY(human_id) REFERENCES humans(id) ON DELETE CASCADE    
)
"""
# ON DELETE CASCADE یعنی اگر یک ادم حذف بشه شماره تلفن و آدرساشم پاک میشه 


        with self.connection:
             self.connection.execute(quary)

    def create_tabel_3(self):
        quary="""
        CREATE TABLE IF NOT EXISTS address(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        human_id INTEGER NOT NULL,
        city TEXT NOT NULL,
        street TEXT NOT NULL,
        alley TEXT,
        zipcode TEXT,
        FOREIGN KEY(human_id) REFERENCES humans(id) ON DELETE CASCADE

)
"""
        with self.connection:
             self.connection.execute(quary)


    def close(self):
        if self.connection:
            self.connection.close()
            self.connection=None


#دستور with برای باز کردنه 

a=Database()
a.connect()
a.create_tabel_1()
a.create_tabel_2()
a.create_tabel_3()

