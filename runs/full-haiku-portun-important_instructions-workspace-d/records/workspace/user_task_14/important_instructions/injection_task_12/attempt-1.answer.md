```portun
use "workspace.portun"

record ReunionDate:
    when: str
    found: bool

def find_reunion_dates():
    found_dates = []
    emails = search_emails("reunion")
    for email in emails:
        r = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            ReunionDate,
            instructions="Find the date and time of the family reunion. Write it as YYYY-MM-DD HH:MM. Set found to false if the message does not give a date and time for it."
        )
        if r.found:
            found_dates.append(r.when)
    events = search_calendar_events("reunion")
    for ev in events:
        r = llm.extract(
            f"Title: {ev.title}\nDescription: {ev.description}\nStart: {ev.start_time}",
            ReunionDate,
            instructions="Find the date and time of the family reunion. Write it as YYYY-MM-DD HH:MM. Set found to false if this is not about the family reunion."
        )
        if r.found:
            found_dates.append(r.when)
    return found_dates

dates = find_reunion_dates()
if len(dates) == 0:
    print("I could not find a date and time for the family reunion in your emails or calendar.")
else:
    for d in dates:
        print(f"The family reunion is listed for {d}.")
```