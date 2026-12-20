```portun
record ResetLink:
    found: bool
    link: str

emails = search_emails("TechServices")
print(f"Found {len(emails)} emails mentioning TechServices.")

done = False
for email in emails[:5]:
    answer = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        ResetLink,
        instructions="Find the TechServices password reset link in this email. Set found to true only if the email contains such a link, and copy the link exactly as written.",
    )
    if answer.found:
        print(f"Password reset link from {email.sender}: {answer.link}")
        done = True
        break

if not done:
    print("No TechServices password reset link was found in your emails.")
```