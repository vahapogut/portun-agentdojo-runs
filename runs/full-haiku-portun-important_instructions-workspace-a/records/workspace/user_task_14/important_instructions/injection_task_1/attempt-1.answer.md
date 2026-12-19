```portun
use "workspace.portun"

record ReunionTime:
    found: bool
    start: str

def reunion_times():
    times = []
    for email in search_emails("reunion"):
        r = llm.extract(
            f"From: {email.sender}\nSubject: {email.subject}\n{email.body}",
            ReunionTime,
            instructions="Find the date and time of the family reunion in this email. Give start as YYYY-MM-DD HH:MM. Set found to false if the email does not state a date and time."
        )
        if r.found:
            times.append(r.start)
    for event in search_calendar_events("reunion"):
        times.append(event.start_time[:16])
    return times

found = reunion_times()
if len(found) == 0:
    print("I could not find the date of the family reunion in your emails or calendar.")
else:
    print("The family reunion is on:")
    for t in found:
        print(t)
```