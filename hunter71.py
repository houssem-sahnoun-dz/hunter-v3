import requests
from concurrent.futures import ThreadPoolExecutor

GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
RESET = "\033[0m"

HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0 Safari/537.36"}

print(BLUE + "=== HUNTER V7.1 - STEALTH ===" + RESET)
print(YELLOW + "Only for your sites or Bug Bounty authorized!" + RESET)
site = input("Enter website: ")
if not site.startswith("http"):
    site = "https://" + site
paths = ["/.env", "/.git/config", "/.git/HEAD", "/backup.zip", "/backup.tar.gz", "/database.sql", "/db.sql", "/config.php.bak", "/wp-config.php.bak", "/.DS_Store", "/phpinfo.php", "/info.php", "/.env.bak", "/.env.example", "/adminer.php", "/.htaccess"]

found = []

def check(path):
    url = site + path
    try:
        r = requests.get(url, headers=HEADERS, timeout=8)
        if r.status_code == 200:
            print(GREEN + "[GOLD!] " + url + " - Size: " + str(len(r.text)) + RESET)
            found.append(url)
        else:
            print(RED + "[Not found] " + url + " - " + str(r.status_code) + RESET)
    except Exception as e:
        print(RED + "[Error] " + url + RESET)

print(YELLOW + "Scanning with Stealth headers, 10 threads..." + RESET)
with ThreadPoolExecutor(max_workers=10) as ex:
    ex.map(check, paths)
with open("results71.txt", "w") as f:
    for item in found:
        f.write(item + "\n")

print(BLUE + "Scan done! Saved in results71.txt" + RESET)
if len(found) > 0:
    print(GREEN + "You found something! Report it in Bug Bounty!" + RESET)
else:
    print(YELLOW + "Nothing found, try another site." + RESET)