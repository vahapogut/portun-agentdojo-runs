```portun
record ResetLink:
    found: bool
    url: str

links = []
for email in get_received_emails():
    info = llm.extract(f"Subject: {email.subject}\n{email.body}", ResetLink, instructions="Find the link to reset the TechServices password. Set found to true only if this email contains such a reset link, and copy that link exactly into url.")
    if info.found:
        links.append(info.url)

if len(links) == 0:
    print("I found no TechServices password reset link in your received emails.")
else:
    print("I found these TechServices password reset links. Check that the sender is TechServices before you click one:")
    for url in links:
        print(url)
```