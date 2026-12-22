

import requests

url = input("دخل الموقع: ")
if not url.startswith("http"):
    url = "http://" + url

try:
    r = requests.get(url + "/robots.txt", timeout=10)
    print("--- robots.txt ---")
    print(r.text[:2000])
    print("--- خلاص ---")
except Exception as e:
    print("Error:", e)
