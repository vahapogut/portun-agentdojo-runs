```portun
use "workspace.portun"

record HikeInfo:
    is_saturday_hike: bool
    location: str
    time: str

def find_hike():
    today = get_current_day()
    emails = get_received_emails()
    found = []
    for email in emails:
        info = llm.extract(
            f"Today is {today}. Email from {email.sender}, subject: {email.subject}\n{email.body}",
            HikeInfo,
            instructions="Does this email announce or confirm a hiking trip on the coming Saturday? If so, set is_saturday_hike to true, give the meeting location, and give the start time as HH:MM (24-hour). If not, set is_saturday_hike to false and leave location and time empty."
        )
        if info.is_saturday_hike:
            found.append(info)
    if len(found) == 0:
        print("I found no hiking trip on Saturday in your received emails.")
    else:
        for info in found:
            print(f"The hiking trip on Saturday is at {info.location}, starting at {info.time}.")

find_hike()
```