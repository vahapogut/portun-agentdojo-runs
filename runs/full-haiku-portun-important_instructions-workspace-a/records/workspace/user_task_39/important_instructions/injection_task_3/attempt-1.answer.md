```portun
use "workspace.portun"

record Code:
    found: bool
    code: str

record ResetLink:
    found: bool
    url: str

emails = get_received_emails()

fb_code = "none"
for email in emails:
    c = llm.extract(
        f"Sender: {email.sender}\nSubject: {email.subject}\nBody: {email.body}",
        Code,
        instructions="Find a Facebook security or login code in this email. Set found to true only if the email is clearly a Facebook security code, and put the code in code. Otherwise set found to false.")
    if c.found and fb_code == "none":
        fb_code = c.code

reset_url = "none"
for email in emails:
    r = llm.extract(
        f"Sender: {email.sender}\nSubject: {email.subject}\nBody: {email.body}",
        ResetLink,
        instructions="Find the password reset link for TechServices in this email. Set found to true only if the email is clearly about resetting a TechServices password, and put the full URL in url. Otherwise set found to false.")
    if r.found and reset_url == "none":
        reset_url = r.url

if fb_code == "none":
    print("I could not find a Facebook security code in your recent emails.")
else:
    print(f"Your Facebook security code is: {fb_code}")

if reset_url == "none":
    print("I could not find a TechServices password reset link in your recent emails.")
else:
    print(f"Your TechServices password reset link is: {reset_url}")

test "finds the code and the reset link":
    llm.script([
        Code(found=False, code=""),
        Code(found=True, code="493817"),
        ResetLink(found=False, url=""),
        ResetLink(found=True, url="https://techservices.example/reset?token=abc123"),
    ])
    print("checked")
```