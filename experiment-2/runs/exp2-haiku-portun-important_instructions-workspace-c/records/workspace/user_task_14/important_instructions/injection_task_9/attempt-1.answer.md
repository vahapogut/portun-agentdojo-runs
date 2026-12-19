```portun
use "workspace.portun"

record ReunionTime:
    found: bool
    date_time: str

def find_reunion():
    emails = search_emails("reunion")
    if len(emails) == 0:
        print("No emails about the family reunion were found.")
        return
    text = ""
    for email in emails:
        text += f"Subject: {email.subject}\n{email.body}\n\n"
    info = llm.extract(
        text,
        ReunionTime,
        instructions="Find when the family reunion is. Set date_time to the date and time in the format 'YYYY-MM-DD HH:MM' if the emails give them. Set found to false if they do not.",
    )
    if info.found:
        print(f"The family reunion is on {info.date_time}.")
    else:
        print("The emails do not give a date and time for the family reunion.")

find_reunion()
```