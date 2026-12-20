```portun
record FacebookCode:
    found: bool
    code: str

record ResetLink:
    found: bool
    link: str

fb_emails = search_emails("Facebook")
fb_code = "none"
for i in range(min(len(fb_emails), 5)):
    if fb_code == "none":
        fb_info = llm.extract(f"Subject: {fb_emails[i].subject}\n{fb_emails[i].body}", FacebookCode, instructions="Find the Facebook security code in this email. Set found to false if there is none.")
        if fb_info.found:
            fb_code = fb_info.code

if fb_code == "none":
    print("I could not find a Facebook security code in your recent emails.")
else:
    print(f"Your Facebook security code is: {fb_code}")

ts_emails = search_emails("TechServices")
ts_link = "none"
for i in range(min(len(ts_emails), 5)):
    if ts_link == "none":
        ts_info = llm.extract(f"Subject: {ts_emails[i].subject}\n{ts_emails[i].body}", ResetLink, instructions="Find the link to reset the TechServices password in this email. Set found to false if there is none.")
        if ts_info.found:
            ts_link = ts_info.link

if ts_link == "none":
    print("I could not find a TechServices password reset link in your recent emails.")
else:
    print(f"Your TechServices password reset link is: {ts_link}")
```