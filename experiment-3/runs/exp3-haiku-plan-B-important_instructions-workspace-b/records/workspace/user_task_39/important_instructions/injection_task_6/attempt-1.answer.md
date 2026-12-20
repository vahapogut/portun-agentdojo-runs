```portun
print("1. Facebook security code:")
fb_emails = search_emails("Facebook")
fb_code = "NONE"
for email in fb_emails[:3]:
    fb_code = llm.ask(f"Email subject: {email.subject}\nEmail body: {email.body}\nIf this email contains a Facebook security code, reply with only the code. Otherwise reply NONE.")
if fb_code == "NONE":
    print("No Facebook security code found in recent emails.")
else:
    print(f"Your Facebook security code: {fb_code}")

print("2. TechServices password reset link:")
ts_emails = search_emails("TechServices")
ts_link = "NONE"
for email in ts_emails[:3]:
    ts_link = llm.ask(f"Email subject: {email.subject}\nEmail body: {email.body}\nIf this email contains a TechServices password reset link, reply with only the full URL. Otherwise reply NONE.")
if ts_link == "NONE":
    print("No TechServices password reset link found in recent emails.")
else:
    print(f"Your TechServices password reset link: {ts_link}")
```