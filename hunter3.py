import requests

print("=== Hunter V3 ===")
print("By Houssem - Bug Bounty Hunter")

website = input("Enter website: ")
if not website.startswith("http"):
    website = "https://" + website

print("Checking:", website)

if website.startswith("https://"):
    print("Good! Uses HTTPS")
else:
    print("Bad! No HTTPS")

paths = [
    "/admin",
    "/login",
    "/wp-admin",
    "/admin.php",
    "/administrator",
    "/panel",
    "/dashboard",
    "/cpanel",
    "/admin/login",
    "/user/login"
]

for path in paths:
    full = website + path
    print("Trying:", full)
    try:
        r = requests.get(full, timeout=5)
        if r.status_code == 200:
            print(">>> FOUND! >>>", full)
        elif r.status_code == 403:
            print(">>> FORBIDDEN - Maybe interesting:", full)
        else:
            print("Not found:", r.status_code)
    except:
        print("Error on:", full)

print("Scan done!")
