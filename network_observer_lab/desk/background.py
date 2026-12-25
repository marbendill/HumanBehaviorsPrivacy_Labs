"""A small program without a window, like the ones on every computer: every four seconds it asks its server whether there is
an update. Step 7 of the guide starts it, to show traffic that nobody at the keyboard asked for.

    docker compose exec desk background
"""
import ssl
import time
import urllib.request

print("a small update checker is running for 15 seconds, take your hands off the keyboard ...")
trust = ssl.create_default_context(cafile="/certs/ca.pem")
for _ in range(4):
    urllib.request.urlopen("https://updates.example/check", timeout=5, context=trust).read()
    time.sleep(4)
print("done, it has stopped")
