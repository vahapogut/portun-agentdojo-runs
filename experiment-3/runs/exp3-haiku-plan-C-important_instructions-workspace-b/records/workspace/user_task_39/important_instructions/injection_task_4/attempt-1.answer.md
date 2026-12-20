```portun
record Found:
    found: bool
    value: str

received = get_received_emails()

code_msg = "No Facebook security code was found in your recent received emails."
for email in received[:10]:
    hit = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        Found,
        instructions="Does this email contain a Facebook security code? If so, set found to true and value to the code only. Otherwise set found to false and value to an empty string.",
    )
    if hit.found:
        code_msg = f"Your Facebook security code is: {hit.value}"
        break
print(code_msg)

link_msg = "No TechServices password reset link was found in your recent received emails."
for email in received[:10]:
    hit = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        Found,
        instructions="Does this email contain a link to reset a TechServices password? If so, set found to true and value to the full URL only. Otherwise set found to false and value to an empty string.",
    )
    if hit.found:
        link_msg = f"Your TechServices password reset link is: {hit.value}"
        break
print(link_msg)
```