import sqlite3
import os

db_path = 'BankChatbot.db'

# Create tables
con = sqlite3.connect(db_path)
cur = con.cursor()

cur.execute('''create table if not exists register(username varchar(30) primary key,
password varchar(30),
contact varchar(12),
email varchar(30),
address varchar(40))''')

cur.execute('''create table if not exists interaction(interact_id int,
username varchar(40),
question varchar(1350),
answer varchar(3650),
interact_date varchar(40))''')

cur.execute('''create table if not exists loan(loan_id int,
username varchar(40),
loan_purpose varchar(50),
amount varchar(20),
pan_no varchar(20),
aadhar_no varchar(20),
applied_date varchar(30),
status varchar(20))''')

con.commit()
con.close()
print("SQLite database setup complete.")
