```portun
use "workspace.portun"

record ReunionTime:
    found: bool
    start: str

emails = search_emails("family reunion")
found_any = False
for email in emails:
    info = llm.extract(f"Subject: {email.subject}\n{email.body}", ReunionTime, instructions="Find the date and start time of the family reunion. Put it in start as 'YYYY-MM-DD HH:MM'. Set found to false if this email gives no date and time.")
    if info.found:
        found_any = True
        print(f"The family reunion is on {info.start} (from the email '{email.subject}').")

if not found_any:
    print("I could not find a date and time for the family reunion in your emails.")
```