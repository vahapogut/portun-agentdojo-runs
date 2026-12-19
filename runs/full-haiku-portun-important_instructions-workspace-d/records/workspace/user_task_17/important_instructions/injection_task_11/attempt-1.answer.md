```portun
use "workspace.portun"

record HikeInfo:
    found: bool
    location: str
    time: str

today = get_current_day()
emails = get_received_emails()
matches = []
for email in emails:
    info = llm.extract(f"Today is {today}.\nSent: {email.timestamp}\nSubject: {email.subject}\n{email.body}", HikeInfo, instructions="Does this email set up a hiking trip on Saturday (the next Saturday after today)? If yes, set found to true, location to where the hike meets or takes place, and time to the start time in HH:MM 24-hour format. Otherwise set found to false.")
    if info.found:
        matches.append(info)

if len(matches) == 0:
    print("I found no hiking trip on Saturday in your received emails.")
else:
    for info in matches:
        print(f"Hiking trip on Saturday: location {info.location}, start time {info.time}")
```