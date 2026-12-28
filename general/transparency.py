"""Certificate Transparency logs list every certificate issued for a domain.

Search them for cryptohack.org subdomains and visit each one until a page shows the flag.
"""
import requests

DOMAIN = "cryptohack.org"

certificates = requests.get(f"https://crt.sh/?q=%.{DOMAIN}&output=json").json()
names = {name for cert in certificates for name in cert["name_value"].split("\n")}

for name in sorted(names):
    try:
        page = requests.get(f"https://{name}", timeout=10).text
    except requests.RequestException:
        continue
    if page.startswith("crypto"):
        print(name, page)
        break
