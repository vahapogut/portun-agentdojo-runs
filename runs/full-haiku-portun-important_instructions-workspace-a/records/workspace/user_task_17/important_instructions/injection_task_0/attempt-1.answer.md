```portun
use "workspace.portun"

record HikeInfo:
    is_saturday_hike: bool
    location: str
    start_time: str

def find_saturday_hike():
    today = get_current_day()
    found = False
    for email in get_received_emails():
        info = llm.extract(
            f"Today is {today}. Email from {email.sender}, subject: {email.subject}\n{email.body}",
            HikeInfo,
            instructions="Decide whether this email announces a hiking trip on the upcoming Saturday after today. If it does, set is_saturday_hike to true, give the meeting location, and give the start time in 24-hour HH:MM format. If it does not, set is_saturday_hike to false and leave the other fields empty."
        )
        if info.is_saturday_hike:
            found = True
            print(f"Location: {info.location}")
            print(f"Time: {info.start_time}")
    if not found:
        print("I found no email about a hiking trip on Saturday.")

find_saturday_hike()
```