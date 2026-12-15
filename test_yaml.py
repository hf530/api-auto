import pytest
import yaml
from utils.request_util import send_get


#1.写一个函数，专门去读刚才那个yaml文件
def get_yaml_data():
	with open("data.yaml", "r", encoding="utf-8") as f:
		return yaml.safe_load(f)

#2.把读出来的数据，塞进我们的“魔法夹子”里
@pytest.mark.parametrize("test_case", get_yaml_data())
def test_get_by_yaml(base_url, test_case):
	#test_case就是yaml里的每一条数据（一个字典）
	post_id = test_case["post_id"]
	expected_title = test_case["expected_title"]

	#3.发请求
	url = base_url + f"/posts/{post_id}"
	r = send_get(url)

	#4.断言：返回title必须和yaml文件里写的一模一样！
	assert r.status_code == 200
	assert r.json()["title"] == expected_title