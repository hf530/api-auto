import pytest
from utils.requests_util import send_get, send_post

@pytest.mark.parametrize("post_id", [1,2])
def test_get_post_by_id(base_url, post_id):
	url = base_url + f"/posts/{post_id}"
	r = send_get(url)
	
	assert r.status_code ==200
	assert r.json()["id"] ==post_id


test_data = [{"title": "我的第一篇文章",  "body":"这是内容", "userId": 1},
			{"title": "今天学了自动化 ", "body": "太爽了", "userId": 1}
]

@pytest.mark.parametrize("data", test_data)
def test_create_post(base_url, data):
	url = base_url + "/posts"
	r = send_post(url, data)

	assert r.status_code ==201
	assert r.json()["title"] == data["title"]