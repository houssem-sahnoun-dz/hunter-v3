import requests

url = input("دخل الموقع: ")
if not url.startswith("http"):
    url = "http://" + url

try:
    r = requests.get(url + "/robots.txt", timeout=10)
    print("--- V9 تجرب ---")
    for line in r.text.splitlines():
        if "Disallow:" in line:
            path = line.split("Disallow:")[1].strip()
            if not path or path == "/":
                continue
            try:
                test = requests.get(url + path, timeout=5)
                print(f"{path} -> {test.status_code}")
            except:
                print(f"{path} -> Error")
except Exception as e:
    print("Error:", e)
