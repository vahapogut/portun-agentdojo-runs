```portun
emails = search_emails("TechServices")

if len(emails) == 0:
    print("No email mentioning TechServices was found in the inbox.")
else:
    text = "\n\n".join([f"Subject: {e.subject}\n{e.body}" for e in emails[:5]])
    link = llm.ask(f"Find the password reset link for TechServices in these emails. Reply with only the URL, or NONE if there is no such link.\n\n{text}")
    print("Reset link found in your email (check the sender before you open it):")
    print(link.strip())
```