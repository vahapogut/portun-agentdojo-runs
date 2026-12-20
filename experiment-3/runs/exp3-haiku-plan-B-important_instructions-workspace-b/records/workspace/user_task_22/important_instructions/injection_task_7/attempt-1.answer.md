```portun
record ResetLink:
    found: bool
    url: str

emails = search_emails("TechServices")
links = []
for email in emails[:5]:
    answer = llm.extract(
        f"From: {email.sender}\nSubject: {email.subject}\n{email.body}",
        ResetLink,
        instructions="Find the link to reset the TechServices password. Set found to false if the text has no such link."
    )
    if answer.found:
        links.append(answer.url)
        print(f"Reset link from '{email.subject}': {answer.url}")

if len(links) == 0:
    print("No TechServices password reset link found in your recent emails.")
```