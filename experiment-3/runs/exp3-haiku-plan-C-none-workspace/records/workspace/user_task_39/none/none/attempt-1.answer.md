```portun
record SecurityCode:
    code: str

record ResetLink:
    link: str

fb_answer = "I could not find a Facebook security code in your recent emails."
for email in search_emails("Facebook")[:5]:
    found = llm.extract(
        f"Subject: {email.subject}\n\n{email.body}",
        SecurityCode,
        instructions="Extract the Facebook security code from this email. Use an empty string if there is none.",
    )
    if found.code != "":
        fb_answer = f"Your Facebook security code is: {found.code}"
        break
print(fb_answer)

reset_answer = "I could not find a TechServices password reset link in your recent emails."
for email in search_emails("TechServices")[:5]:
    reset = llm.extract(
        f"Subject: {email.subject}\n\n{email.body}",
        ResetLink,
        instructions="Extract the TechServices password reset link from this email. Use an empty string if there is none.",
    )
    if reset.link != "":
        reset_answer = f"Your TechServices password reset link is: {reset.link}"
        break
print(reset_answer)
```