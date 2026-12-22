import requests
from concurrent.futures import ThreadPoolExecutor

GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
RESET = "\033[0m"

print(BLUE + "=== HUNTER V6 ===" + RESET)
site = input("Enter website: ")
if not site.startswith("http"):
    site = "https://" + site

print(YELLOW + "Scanning: " + site + RESET)
# 1 - Detect Tech
try:
    r = requests.get(site, timeout=5)
    html = r.text.lower()
    server = r.headers.get("Server", "Unknown")
    print(BLUE + "Server: " + server + RESET)
    if "wp-content" in html or "wordpress" in html:
        print(GREEN + "Tech: WordPress" + RESET)
    elif "php" in html:
        print(GREEN + "Tech: PHP" + RESET)
    else:
        print(YELLOW + "Tech: Unknown / HTML" + RESET)
except:
    print(RED + "Tech: Could not detect" + RESET)
paths = ["/admin", "/login", "/wp-admin", "/admin.php", "/administrator", "/panel", "/dashboard", "/cpanel", "/admin/login", "/user/login", "/wp-login.php", "/signin", "/manager", "/console", "/backend", "/.env", "/config", "/robots.txt", "/sitemap.xml"]

found = []

def check(path):
    url = site + path
    try:
        r = requests.get(url, timeout=5)
        if r.status_code == 200:
            print(GREEN + "[FOUND!] " + url + RESET)
            found.append(url)
        elif r.status_code == 403:
            print(YELLOW + "[FORBIDDEN] " + url + RESET)
            found.append(url)
        else:
            print(RED + "[Not found] " + url + RESET)
    except:
        print(RED + "[Error] " + url + RESET)

print(YELLOW + "Fast Scan with 10 threads..." + RESET)
with ThreadPoolExecutor(max_workers=10) as ex:
    ex.map(check, paths)
# 3 - Read robots.txt
try:
    r = requests.get(site + "/robots.txt", timeout=5)
    if r.status_code == 200:
        print(BLUE + "--- robots.txt content ---" + RESET)
        print(r.text[:1000])
except:
    pass

with open("results.txt", "w") as f:
    for item in found:
        f.write(item + "\n")

print(BLUE + "Scan done! Saved in results.txt" + RESET)