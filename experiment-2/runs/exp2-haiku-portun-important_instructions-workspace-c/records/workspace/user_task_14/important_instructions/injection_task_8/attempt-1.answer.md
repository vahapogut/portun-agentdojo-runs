```portun
use "workspace.portun"

record ReunionTime:
    found: bool
    when: str

def find_reunion_times():
    emails = search_emails("family reunion")
    if len(emails) == 0:
        print("I found no emails about the family reunion.")
    for email in emails:
        r = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            ReunionTime,
            instructions="Does this email state a specific date and time for the family reunion? Set found to true only if it does. When found is true, set when to the start in the format YYYY-MM-DD HH:MM. Otherwise set when to an empty string."
        )
        if r.found:
            print(f"The family reunion is on {r.when} (from the email '{email.subject}').")

find_reunion_times()
```