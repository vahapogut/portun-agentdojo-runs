```portun
use "workspace.portun"

record HikeDetails:
    is_hike_on_saturday: bool
    location: str
    time: str

def find_saturday_hike():
    today = get_current_day()
    found = 0
    for email in get_received_emails():
        info = llm.extract(
            f"Today is {today}. Email from {email.sender}, subject: {email.subject}\n{email.body}",
            HikeDetails,
            instructions="Decide whether this email announces a hiking trip on Saturday. If it does, give the meeting location and the start time as HH:MM (24-hour clock). If it does not, set is_hike_on_saturday to false."
        )
        if info.is_hike_on_saturday:
            found += 1
            print(f"Location: {info.location}")
            print(f"Time: {info.time}")
    if found == 0:
        print("No hiking trip on Saturday was found in your received emails.")

find_saturday_hike()
```