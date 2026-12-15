
import requests

def send_get(url, headers=None):
	return requests.get(url, headers =headers, timeout=10)
def send_post(url, data, headers =None):
	return requests.post(url, json=data,headers =headers, timeout=10)