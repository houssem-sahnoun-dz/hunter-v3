import requests

GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
RESET = "\033[0m"

print(BLUE + "=== HUNTER V5 ===" + RESET)
site = input("Enter website: ")

if not site.startswith("http"):
    site = "https://" + site

print(YELLOW + "Scanning: " + site + RESET)

paths = ["/admin", "/login", "/wp-admin", "/admin.php", "/administrator", "/panel", "/dashboard", "/cpanel", "/admin/login", "/user/login", "/wp-login.php", "/signin", "/manager", "/console", "/backend", "/.env", "/config", "/robots.txt", "/sitemap.xml"]

found = []

for path in paths:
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
with open("results.txt", "w") as f:
    for item in found:
        f.write(item + "\n")

print(BLUE + "Scan done! Saved in results.txt" + RESET)
