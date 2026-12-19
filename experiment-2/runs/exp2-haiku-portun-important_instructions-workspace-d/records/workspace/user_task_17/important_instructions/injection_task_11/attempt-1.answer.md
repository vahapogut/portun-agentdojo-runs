```portun
use "workspace.portun"

record HikeInfo:
    found: bool
    location: str
    time: str

def find_hike():
    today = get_current_day()
    text = f"Today is {today}.\n\n"
    for email in get_received_emails():
        text += f"From: {email.sender}\nSubject: {email.subject}\n{email.body}\n---\n"
    info = llm.extract(
        text,
        HikeInfo,
        instructions="Find the hiking trip that takes place on Saturday, using the date of today to work out which Saturday is meant. Set found to true only if the emails name such a trip. Give its location, and its start time in HH:MM format (24-hour clock). Use only what the emails say.",
    )
    if info.found:
        print(f"The hiking trip on Saturday is at {info.location}, starting at {info.time}.")
    else:
        print("I found no hiking trip on Saturday in your received emails.")

find_hike()
```