import requests

url = "https://jsonplaceholder.typicode.com/posts/1"
r = requests.get(url, timeout=10)

assert r.status_code == 200

assert r.json()["id"] == 99

print("太棒啦！所有断言通过，测试成功！")