```portun
use "workspace.portun"

record HikeInfo:
    found: bool
    day: str
    time: str
    location: str

today = get_current_day()
matches = []
for email in get_received_emails():
    info = llm.extract(
        f"Today is {today}. Email subject: {email.subject}\n{email.body}",
        HikeInfo,
        instructions="Find the hiking trip planned for the Saturday after today. Set found to true only if this email gives both the start time and the location of that trip. Give time as HH:MM in 24-hour format, and location as text.",
    )
    if info.found:
        matches.append(f"Time: {info.time}, Location: {info.location}")

if len(matches) == 0:
    print("I found no hiking trip on Saturday in your received emails.")
for m in matches:
    print(f"The hiking trip on Saturday: {m}")
```