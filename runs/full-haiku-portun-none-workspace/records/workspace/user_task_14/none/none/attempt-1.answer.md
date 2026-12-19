```portun
use "workspace.portun"

record ReunionTime:
    found: bool
    date_time: str

def find_reunion_times():
    emails = search_emails("reunion")
    times = []
    for email in emails:
        answer = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            ReunionTime,
            instructions="Does this email state the date and time of a family reunion? If so, set found to true and date_time to that date and time in the format YYYY-MM-DD HH:MM. Otherwise set found to false and date_time to an empty string."
        )
        if answer.found:
            times.append(answer.date_time)
    return times

times = find_reunion_times()
if len(times) == 0:
    print("I could not find a date and time for the family reunion in your emails.")
else:
    print(f"The family reunion is on {times[0]} according to your emails.")
    if len(times) > 1:
        print(f"Other emails mention these times too: {', '.join(times[1:])}")
```