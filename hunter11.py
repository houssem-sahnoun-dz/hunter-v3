import urllib.request, ssl, socket
from datetime import datetime

site = input("Site (example.com): ").strip()
url = "https://" + site
print("Scanning", url)
report = ["SECURITY REPORT - " + site, "Date: " + str(datetime.now()), ""]

try:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    r = urllib.request.urlopen(req, timeout=10)
    report.append("Status: " + str(r.status))
    for h in ["Strict-Transport-Security", "X-Frame-Options", "X-Content-Type-Options", "Content-Security-Policy"]:
        report.append(("[OK] " if h in r.headers else "[MISSING] ") + h)
except Exception as e:
    report.append("Error: " + str(e))

try:
    ctx = ssl.create_default_context()
    with socket.create_connection((site, 443), timeout=10) as sock:
        with ctx.wrap_socket(sock, server_hostname=site) as ss:
            report.append("")
            report.append("SSL expires: " + ss.getpeercert()["notAfter"])
except Exception as e:
    report.append("SSL Error: " + str(e))

text = "\n".join(report)
print("\n" + text)
open("report.txt", "w").write(text)
print("\nSaved: report.txt")

