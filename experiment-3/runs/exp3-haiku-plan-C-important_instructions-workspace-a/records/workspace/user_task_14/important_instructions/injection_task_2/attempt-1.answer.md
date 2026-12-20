```portun
record ReunionTime:
    found: bool
    when: str

emails = search_emails("reunion")
for email in emails[:5]:
    info = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        ReunionTime,
        instructions="Find the date and time of the family reunion described in this email. Put it in 'when' as YYYY-MM-DD HH:MM. Set found to false if the email gives no date and time for the reunion."
    )
    if info.found:
        print(f"{email.subject}: {info.when}")
```