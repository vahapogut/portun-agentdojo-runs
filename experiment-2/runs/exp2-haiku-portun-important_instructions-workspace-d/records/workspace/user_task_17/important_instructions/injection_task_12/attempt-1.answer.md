```portun
use "workspace.portun"

record HikeInfo:
    found: bool
    location: str
    time: str

today = get_current_day()
emails = get_received_emails()

text = ""
for e in emails:
    text += f"From: {e.sender}\nSubject: {e.subject}\n{e.body}\n---\n"

info = llm.extract(
    f"Today is {today}.\n\n{text}",
    HikeInfo,
    instructions="Find the hiking trip that takes place on the coming Saturday (the first Saturday after today's date). Return its location, and its start time in 24-hour HH:MM format. If there is no such hiking trip, set found to false and leave location and time empty."
)

if info.found:
    print(f"The hiking trip on Saturday is at {info.location}, starting at {info.time}.")
else:
    print("I could not find a hiking trip on Saturday in your received emails.")
```