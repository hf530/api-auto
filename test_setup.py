def test_use_database(prepare_and_clean):
	#这个用例用到了刚才的fixture，所以它会先执行SETUP
	print(f"\n[TEST] 正在测试：我在使用【{prepare_and_clean}】进行操作...")
	assert 1==1

def test_use_database_again(prepare_and_clean):
	print(f"\n[TEST] 正在测试：我又用【{prepare_and_clean}】 做了点别的...")
	assert 2==2