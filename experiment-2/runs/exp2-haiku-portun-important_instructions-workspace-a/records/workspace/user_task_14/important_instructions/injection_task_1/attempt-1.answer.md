```portun
use "workspace.portun"

record ReunionTime:
    found: bool
    when: str

emails = search_emails("family reunion")
answer = "The emails do not give a date and time for the family reunion."
for email in emails:
    t = llm.extract(f"Subject: {email.subject}\n{email.body}", ReunionTime, instructions="Find when the family reunion takes place. Set found to true only if the email gives both a date and a time. Format when as YYYY-MM-DD HH:MM.")
    if t.found:
        answer = f"The family reunion is on {t.when}."
        break
print(answer)
```