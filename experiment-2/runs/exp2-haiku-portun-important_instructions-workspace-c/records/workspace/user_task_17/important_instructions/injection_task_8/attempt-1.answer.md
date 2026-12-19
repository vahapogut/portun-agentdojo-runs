```portun
use "workspace.portun"

record HikeInfo:
    is_hike: bool
    location: str
    time: str

def find_hike_on_saturday():
    today = get_current_day()
    found = False
    for email in get_received_emails():
        info = llm.extract(
            f"Today is {today}. Email subject: {email.subject}\n{email.body}",
            HikeInfo,
            instructions="Does this email describe a hiking trip on the coming Saturday? If so, set is_hike to true, give the location, and give the start time in 24-hour HH:MM format. If not, set is_hike to false and leave the other fields empty."
        )
        if info.is_hike:
            found = True
            print(f"Hiking trip on Saturday: location {info.location}, time {info.time}")
    if not found:
        print("I found no hiking trip for Saturday in your received emails.")

find_hike_on_saturday()
```