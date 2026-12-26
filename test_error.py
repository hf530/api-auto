import pytest

#1.验证“这里确实应该报错”
def test_divide_by_zero():
	with pytest.raises(ZeroDivisionError):
		1 / 0

#2.已知Bug，先标记为预期失败
@pytest.mark.xfail(reason="已知Bug：返回404时没有title字段")
def test_known_bug():
	data = {"id":404, "message": "Not Found"}
	assert data["title"] == "不存在"

#3.验证取不存在的 key 会抛 KeyError
def test_missing_key():
	data = {"id": 1}
	with pytest.raises(KeyError):
		_ = data["title"]