import webbrowser
import time
import secrets
import string
import random

N = 1

url = ["http://127.0.0.1:8000/","http://127.0.0.1:8000/Election_page/","http://127.0.0.1:8000/Result/","http://127.0.0.1:8000/notifications/"]

while True:
    for u in url:
        res = ''.join(secrets.choice(string.ascii_uppercase + string.digits)for i in range(N))
        webbrowser.open(u)
        time.sleep(random.randint(1, 4))





