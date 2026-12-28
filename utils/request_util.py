import requests
from utils.logger import logger

def send_get(url, headers=None):
	logger.info(f"GET 请求地址：{url}")
	resp = requests.get(url, headers =headers, timeout=10)
	logger.info(f"GET 响应状态码：{resp.status_code}")
	return resp

def send_post(url, data, headers =None):
	logger.info(f"POST 请求地址：{url}, 请求数据： {data}")
	resp = requests.post(url, json=data,headers =headers, timeout=10)
	logger.info(f"响应状态码： {resp.status_code}")
	return resp