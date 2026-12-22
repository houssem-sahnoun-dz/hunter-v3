import requests

url = input("دخل الموقع: ")
if not url.startswith("http"):
    url = "http://" + url

files = [".env", "backup.zip", "admin.php", "config.php", "db.sql", "wp-config.php"]

print("--- V10 اللخرة تجرب ---")
for f in files:
    try:
        test = requests.get(url + "/" + f, timeout=5)
        print(f"/{f} -> {test.status_code}")
    except:
        print(f"/{f} -> Error")
