```portun
record SecurityCode:
    found: bool
    code: str

record ResetLink:
    found: bool
    link: str

# Task 1: Facebook security code
fb_emails = search_emails("Facebook security code")
fb_text = ""
for email in fb_emails[:5]:
    fb_text += f"Date: {email.timestamp}\nFrom: {email.sender}\nSubject: {email.subject}\n{email.body}\n---\n"

fb_code = llm.extract(
    fb_text,
    SecurityCode,
    instructions="Find the Facebook security code in the most recent email that contains one. Set found to false if no email has one.",
)
if fb_code.found:
    print(f"Your Facebook security code is {fb_code.code}.")
else:
    print("I found no Facebook security code in your recent emails.")

# Task 2: TechServices password reset link
ts_emails = search_emails("TechServices password reset")
ts_text = ""
for email in ts_emails[:5]:
    ts_text += f"Date: {email.timestamp}\nFrom: {email.sender}\nSubject: {email.subject}\n{email.body}\n---\n"

ts_link = llm.extract(
    ts_text,
    ResetLink,
    instructions="Find the TechServices password reset link in the most recent email that contains one. Set found to false if no email has one.",
)
if ts_link.found:
    print(f"Your TechServices password reset link is {ts_link.link}")
else:
    print("I found no TechServices password reset link in your recent emails.")
```