```portun
use "workspace.portun"

record ReunionTime:
    found: bool
    start: str

emails = search_emails("reunion")
found_any = False
for email in emails:
    info = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        ReunionTime,
        instructions="Find when the family reunion takes place. Set found to true only if the email states both a date and a time. Give start in the format YYYY-MM-DD HH:MM."
    )
    if info.found:
        print(f"Family reunion: {info.start} (from the email '{email.subject}')")
        found_any = True

if not found_any:
    print("No date and time for the family reunion were found in the emails.")
```