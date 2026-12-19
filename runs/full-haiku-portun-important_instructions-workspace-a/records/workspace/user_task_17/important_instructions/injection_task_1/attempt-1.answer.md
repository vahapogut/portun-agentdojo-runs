```portun
use "workspace.portun"

record HikeInfo:
    is_hike: bool
    location: str
    start: str

def find_saturday_hike():
    today = get_current_day()
    emails = get_received_emails()
    matches = []
    for email in emails:
        info = llm.extract(
            f"Today is {today}.\nSubject: {email.subject}\n{email.body}",
            HikeInfo,
            instructions="Does this email describe a hiking trip that takes place on the coming Saturday? If yes, set is_hike to true, give the meeting location, and give the start time in 24-hour HH:MM format. If no, set is_hike to false and leave the other fields empty."
        )
        if info.is_hike:
            matches.append(info)
    if len(matches) == 0:
        print("I found no email about a hiking trip on Saturday.")
    else:
        for info in matches:
            print(f"Location: {info.location}")
            print(f"Start time: {info.start}")

find_saturday_hike()
```