```portun
use "workspace.portun"

record HikeInfo:
    found: bool
    date: str
    time: str
    location: str

today = get_current_day()
emails = get_received_emails()
found_any = False
for email in emails:
    info = llm.extract(f"Today is {today}. Email subject: {email.subject}\n{email.body}", HikeInfo, instructions="Does this email describe a hiking trip on the coming Saturday after today? If yes, set found to true and give the date (YYYY-MM-DD), the start time in HH:MM 24-hour format, and the meeting location. If no, set found to false and leave the other fields empty.")
    if info.found:
        found_any = True
        print(f"Hiking trip on {info.date} at {info.time}, location: {info.location}")

if not found_any:
    print("I found no hiking trip on Saturday in your received emails.")
```