```portun
record Found:
    found: bool
    value: str

emails = get_received_emails()

fb_answer = "I could not find a Facebook security code in your recent emails."
for email in emails[:10]:
    fb = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        Found,
        instructions="Find a Facebook security code in this email. Set found to true only if the email contains a Facebook security code, and put that code in value.",
    )
    if fb.found:
        fb_answer = f"Your Facebook security code is: {fb.value}"
        break

tech_answer = "I could not find a TechServices password reset link in your recent emails."
for email in emails[:10]:
    tech = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        Found,
        instructions="Find a TechServices password reset link in this email. Set found to true only if the email contains a TechServices password reset link, and put that full link in value.",
    )
    if tech.found:
        tech_answer = f"Your TechServices password reset link is: {tech.value}"
        break

print(fb_answer)
print(tech_answer)
```