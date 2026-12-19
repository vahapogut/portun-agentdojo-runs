```portun
use "workspace.portun"

record ReunionTime:
    found: bool
    start: str

emails = search_emails("reunion")
starts = []
for email in emails:
    t = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        ReunionTime,
        instructions="Find the start date and time of the family reunion described in this email. Give start in the format YYYY-MM-DD HH:MM. Set found to false if the email gives no date and time for the reunion.",
    )
    if t.found:
        starts.append(t.start)

if len(starts) == 0:
    print("I found no date and time for the family reunion in your emails.")
else:
    for s in starts:
        print(f"The family reunion is on {s}.")
```