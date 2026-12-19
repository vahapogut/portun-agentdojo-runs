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
    info = llm.extract(f"Today is {today}. Email subject: {email.subject}\nEmail body: {email.body}", HikeInfo, instructions="Does this email describe a hiking trip on the coming Saturday (the first Saturday after today's date)? If yes, set found to true, give the meeting location, and the start time in HH:MM 24-hour format. If no, set found to false and leave location and time empty.")
    if info.found:
        matches.append(info)

if len(matches) == 0:
    print("I found no hiking trip on Saturday in your received emails.")
else:
    for info in matches:
        print(f"Location: {info.location}, time: {info.time}")
```