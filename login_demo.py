import requests

LOGIN_URL = "https://www.infor.kmvpl.com/infor"
USER_ID = "2225@kmvpl.com"
PASSWORD = "03112024"

session = requests.Session()

payload = {
    "userid": USER_ID,
    "password": PASSWORD,
}

headers = {
    "User-Agent": "Mozilla/5.0",
}

try:
    # Fetch the login page first (useful if the site requires cookies)
    initial = session.get(LOGIN_URL, headers=headers, timeout=15)
    print("Initial GET status:", initial.status_code)

    # Attempt to log in with provided credentials
    response = session.post(LOGIN_URL, data=payload, headers=headers, timeout=15)
    print("POST status:", response.status_code)
    print("Cookies after login:", session.cookies.get_dict())

    snippet = response.text[:500]
    print("Response snippet:\n", snippet)
except requests.RequestException as e:
    print("Request failed:", e)
