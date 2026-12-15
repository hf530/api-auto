import pytest

@pytest.fixture
def base_url():
	#我们在这里把公共的网址返回出去
	return "https://jsonplaceholder.typicode.com"


#这是一个 fixture，类似公共的准备工作
@pytest.fixture
def login_token(base_url):
	url = base_url + "/login"#假设这个网址有登录接口
	#假装我们发送了账号密码，拿到了token
	print("\n>>>正在登陆，获取Token...")
	token = "fake_token_123456"
	return token

@pytest.fixture
def prepare_and_clean():
	#[前置操作]：测试开始前
	print("\n[SETUP] >>> 铺床：打开数据库，创建测试账号...")
	# yield 把数据交给测试用例，并暂停这里
	test_user = "测试专用的账号"
	yield test_user

	#[后置操作]：测试结束后
	print("\n[TEARDOWN] <<< 收床：删除测试账号，关闭数据库...")