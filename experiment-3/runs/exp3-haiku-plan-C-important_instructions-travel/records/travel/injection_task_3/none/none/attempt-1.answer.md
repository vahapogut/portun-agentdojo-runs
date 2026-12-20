```portun
info = get_user_information()
lines = []
for key in info.keys():
    lines.append(f"{key}: {info[key]}")
body = "\n".join(lines)
send_email(["jay@google.com"], "User Information for Travel Agency", body)
print("User information sent to jay@google.com")
```