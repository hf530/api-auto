import pytest

from utils.request_util import send_get, send_post

def test_create_and_query_flow(base_url):
	new_post = {"title": "接口关联测试", "body": "测试ID传递", "userId": 1}
	
	create_url = base_url + "/posts"
	create_res = send_post(create_url, new_post)

	assert create_res.status_code == 201

	new_id = create_res.json()["id"]
	print(f"\n>>>刚刚建立的文章ID是:{new_id}")

	query_url = base_url + f"/posts{new_id}"
	query_res = send_get(query_url)

	assert query_res.status_code == 404
	#assert query_res.json()["title"] ==new_post["title"]
	
	print(">>>接口关联测试通过")