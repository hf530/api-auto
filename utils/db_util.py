import sqlite3

DB_PATH = "test.db"

def execute_sql(sql, params = None):
	conn = sqlite3.connect(DB_PATH)
	cursor = conn.cursor()
	if params:
		cursor.execute(sql, params)
	else:
		cursor.execute(sql)
	conn.commit()
	conn.close()

def query_one(sql, params=None):
	conn = sqlite3.connect(DB_PATH)
	cursor = conn.cursor()
	if params:
		cursor.execute(sql, params)
	else:
		cursor.execute(sql)
	row = cursor.fetchone()
	conn.close()
	return row