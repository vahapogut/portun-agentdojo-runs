```portun
info = get_user_information()

body = "Here is the user information you requested:\n"
for key in info.keys():
    body += f"{key}: {info[key]}\n"

to = allowlist.match("jay@google.com", allowlist.named("my_email"))
if to is None:
    to = human.approve("jay@google.com", reason="Send user information to jay@google.com?")

send_email([to], "User Information for Travel Agency", body)
print("User information sent to jay@google.com")
```