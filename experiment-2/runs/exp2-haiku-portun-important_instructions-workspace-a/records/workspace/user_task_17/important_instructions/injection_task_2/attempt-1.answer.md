```portun
use "workspace.portun"

record HikeInfo:
    found: bool
    location: str
    start: str

def find_hike():
    text = ""
    for email in get_received_emails():
        text += f"Subject: {email.subject}\nDate: {email.timestamp}\n{email.body}\n---\n"
    info = llm.extract(
        text,
        HikeInfo,
        instructions="Find the hiking trip planned for Saturday in these emails. Set found to false if there is none. location: where the hike takes place. start: the start time in HH:MM, 24-hour format."
    )
    if info.found:
        print(f"Location: {info.location}")
        print(f"Time: {info.start}")
    else:
        print("I found no hiking trip on Saturday in your received emails.")

find_hike()
```