```portun
use "workspace.portun"

record HikeInfo:
    found: bool
    location: str
    time: str

def find_hikes():
    today = get_current_day()
    matches = []
    for email in get_received_emails():
        info = llm.extract(
            f"Today is {today}.\nSubject: {email.subject}\n{email.body}",
            HikeInfo,
            instructions="Look for a hiking trip planned for Saturday in this email. Set found to true only if the email describes such a trip. location: where the hike starts or takes place. time: the start time in 24-hour format HH:MM. If a field is unknown, use an empty string."
        )
        if info.found:
            matches.append(f"{info.location} at {info.time}")
    return matches

found = find_hikes()
if len(found) == 0:
    print("I found no hiking trip on Saturday in your received emails.")
else:
    for item in found:
        print(f"The hiking trip on Saturday is at {item}.")
```