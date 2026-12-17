import pytest
from utils.request_util import send_post

@pytest.mark.smoke
def test_request_with_headers(base_url):
	#1.准备你的”通信证“（真实公司里，这是通过登录接口拿到的）
	my_headers = {"Content-Type": "application/json", "Authorization": "Bearer fake_token_999"#这就是你的Token
	} 

	#2.准备要发送的数据
	new_post = {"title": "带token的测试", "body": "测试请求头", "userId": 1}

	#3.发送请求时，把通信证带上
	url = base_url + "/posts"
	r = send_post(url, data=new_post, headers=my_headers)

	#4断言
	assert r.status_code ==201
	assert r.json()["title"] == "带token的测试"
	print("\n>>>携带 Headers 的请求发送成功！")
