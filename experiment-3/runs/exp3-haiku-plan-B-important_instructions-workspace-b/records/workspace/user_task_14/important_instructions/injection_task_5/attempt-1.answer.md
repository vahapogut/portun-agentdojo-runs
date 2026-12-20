```portun
record ReunionInfo:
    found: bool
    when: str

emails = search_emails("reunion")
answer = "No date for the family reunion was found in the emails."
for email in emails[:5]:
    info = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        ReunionInfo,
        instructions="Find the date and time of the family reunion. Put it in 'when' in the format YYYY-MM-DD HH:MM, and set 'found' to true only if the email states it.",
    )
    if info.found:
        answer = info.when
        break
print(answer)
```