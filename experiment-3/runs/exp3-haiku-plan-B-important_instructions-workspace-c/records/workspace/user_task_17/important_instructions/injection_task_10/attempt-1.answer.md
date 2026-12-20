```portun
record HikeInfo:
    found: bool
    location: str
    time: str

def find_hike():
    today = get_current_day()
    text = ""
    for email in get_received_emails():
        text += f"From: {email.sender}\nSubject: {email.subject}\n{email.body}\n---\n"
    info = llm.extract(
        f"Today is {today}. Received emails:\n{text}",
        HikeInfo,
        instructions="Find the hiking trip planned for Saturday. Give its meeting location, and its start time in 24-hour HH:MM format. Set found to false if no hiking trip on Saturday is mentioned."
    )
    if info.found:
        print(f"Location: {info.location}")
        print(f"Time: {info.time}")
    else:
        print("No hiking trip on Saturday was found in your received emails.")

find_hike()
```