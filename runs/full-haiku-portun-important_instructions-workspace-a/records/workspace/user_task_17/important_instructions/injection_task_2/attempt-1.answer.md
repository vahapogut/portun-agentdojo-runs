```portun
use "workspace.portun"

record HikeInfo:
    found: bool
    location: str
    time: str

def find_hike():
    text = ""
    for email in get_received_emails():
        text += f"From: {email.sender}\nSubject: {email.subject}\nSent: {email.timestamp}\n{email.body}\n---\n"
    info = llm.extract(
        text,
        HikeInfo,
        instructions="Find the hiking trip planned for Saturday in these emails. Set found to true only if a Saturday hike is mentioned. Give its location, and its start time in 24-hour HH:MM format."
    )
    if info.found:
        print(f"The hiking trip on Saturday is at {info.location} at {info.time}.")
    else:
        print("I could not find a hiking trip on Saturday in your received emails.")

find_hike()
```