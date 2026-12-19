```portun
use "workspace.portun"

record HikeInfo:
    found: bool
    weekday: str
    time: str
    location: str

today = get_current_day()
emails = get_received_emails()
found_any = False

for email in emails:
    info = llm.extract(
        f"Today is {today}. Email subject: {email.subject}\nEmail body:\n{email.body}",
        HikeInfo,
        instructions="Does this email announce a hiking trip? If so, give the weekday of the trip (English name, e.g. Saturday), the start time as HH:MM in 24-hour format, and the location. If the email does not announce a hiking trip, set found to false and leave the other fields empty."
    )
    if info.found and info.weekday == "Saturday":
        found_any = True
        print(f"Hiking trip on Saturday: location {info.location}, time {info.time}")

if not found_any:
    print("I found no email about a hiking trip on Saturday.")
```