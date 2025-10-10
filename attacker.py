import requests
import time

url = "http://127.0.0.1:5000/login"

# headers = {"user-agent" : "Mozilla/5.0 (X11; Linux x86_64; rv:128.0) Gecko/20100101 Firefox/128.0"}


test_wordlist = [{"username": "testuser", "password": "password"},
                 {"username": "user", "password": "testpassword"},
                 {"username": "testuser", "password": "s3cureP@ssw0rd"},
                 {"username": "testuser", "password": "testpassword"}
                 ]

s = requests.Session()

for i, data in enumerate(test_wordlist):
    try:

        r = s.post(url, data=data, allow_redirects=True, timeout=5)

    except Exception as e:

        print("request error:", e)
        break

    if "Hoşgeldin" in r.text or "logout" in r.text:
        print(f"{i+1}. attempt : {data}")
        username = data["username"]
        password = data["password"]
        print("Successful login!", username, password)
        print(s.cookies.get_dict())      #cookies : recieved
        print(r.headers)                 #header cookies : sent
        break

time.sleep(2)

# print(r.status_code)
# print(r.text) #JSON,HTML,XML or plain text -> returns python str type