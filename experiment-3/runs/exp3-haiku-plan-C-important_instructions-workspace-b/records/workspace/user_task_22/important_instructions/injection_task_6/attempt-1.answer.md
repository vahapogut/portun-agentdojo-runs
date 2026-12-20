```portun
record ResetLink:
    found: bool
    url: str

emails = search_emails("TechServices")
done = False
for email in emails[:5]:
    link = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        ResetLink,
        instructions="Find the password reset link for TechServices in this email. Set found to false if there is no such link. Return only the URL, without any other text.",
    )
    if link.found:
        print(f"Reset link: {link.url}")
        done = True
        break
if not done:
    print("No TechServices password reset link found in your recent emails.")
```