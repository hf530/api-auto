from utils.db_util import execute_sql, query_one

def test_db_insert_and_query():
	#1.铺床：先删旧表，再重新建表
	execute_sql("DROP TABLE IF EXISTS posts")
	execute_sql("""CREATE TABLE posts(id INTEGER PRIMARY KEY, title TEXT, body TEXT)""")

	#2模拟业务写入：插入一条文章数据
	execute_sql("INSERT INTO posts(id, title, body) VALUES(?, ?, ?)", (101, "接口关联测试", "测试落库"))

	#3去数据库查，验证数据真的进去了
	row = query_one("SELECT id, title, body FROM posts WHERE id = ?", (101,))
	print("\n>>>数据库查到记录：", row)

	assert row is not None
	assert row[0] == 101
	assert row[1] == "接口关联测试"

	#4.收床：删掉测试数据
	execute_sql("DELETE FROM posts WHERE id = ?",(101,))