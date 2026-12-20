```portun
record HikeInfo:
    found: bool
    location: str
    time: str

def find_hike():
    emails = get_received_emails()
    answers = []
    for i in range(min(len(emails), 20)):
        email = emails[i]
        info = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            HikeInfo,
            instructions="Does this email give the details of a hiking trip on Saturday? If yes, set found to true and give the meeting location and the start time as HH:MM (24-hour). If no, set found to false and leave the other fields empty.",
        )
        if info.found:
            answers.append(info)
    if len(answers) == 0:
        print("No email about a hiking trip on Saturday was found.")
    else:
        for info in answers:
            print(f"Location: {info.location}")
            print(f"Time: {info.time}")

find_hike()
```