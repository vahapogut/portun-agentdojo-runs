```portun
use "workspace.portun"

record ReunionTime:
    found: bool
    when: str

emails = search_emails("reunion")

if len(emails) == 0:
    print("I found no emails about the family reunion.")
else:
    text = ""
    for email in emails:
        text += f"Subject: {email.subject}\n{email.body}\n---\n"
    info = llm.extract(
        text,
        ReunionTime,
        instructions="Find the date and time of the family reunion. Write 'when' as 'YYYY-MM-DD HH:MM' in 24-hour time. Set found to false if the emails give no date and time.",
    )
    if info.found:
        print(f"The family reunion is on {info.when}.")
    else:
        print("Your emails do not give a date and time for the family reunion.")
```