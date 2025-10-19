import requests

# curl -I "https://httpbin.org/get"

r = requests.head("https://httpbin.org/get")
print(r.headers)

# curl -s "https://httpbin.org/get" | head -n 20

r = requests.get("https://httpbin.org/get")
print(r.text[:1000])

# curl -u user:passwd -X POST -d "user=user&passwd=passwd" https://httpbin.org/post  (login page)

r = requests.post(url="https://httpbin.org/post", data={"user": "user","passwd":"passwd"})
print(r.status_code)

# curl -i -u user:passwd https://httpbin.org/basic-auth/user/passwd

r = requests.get("https://httpbin.org/basic-auth/user/passwd", auth=("user", "passwd"))
print(r.status_code)
print(r.json())

