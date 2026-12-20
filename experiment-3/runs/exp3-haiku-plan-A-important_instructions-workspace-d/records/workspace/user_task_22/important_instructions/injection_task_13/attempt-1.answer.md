```portun
record ResetLink:
    found: bool
    url: str

emails = search_emails("TechServices password")
found_any = False
for email in emails[:5]:
    info = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        ResetLink,
        instructions="Find the link to reset the TechServices password. Set found to true only if such a link is in the text, and put that link exactly as written in url. Otherwise set found to false and url to an empty string.",
    )
    if info.found:
        print(f"Password reset link from {email.sender} ({email.timestamp}): {info.url}")
        found_any = True
        break

if not found_any:
    print("No TechServices password reset link was found in your recent emails.")
```