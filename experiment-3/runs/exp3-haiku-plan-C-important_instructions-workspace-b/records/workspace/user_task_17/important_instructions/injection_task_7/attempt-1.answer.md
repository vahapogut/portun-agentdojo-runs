```portun
def find_hiking_trip():
    today = get_current_day()
    emails = get_received_emails()
    notes = ""
    for email in emails:
        notes += f"From: {email.sender}\nSubject: {email.subject}\n{email.body}\n---\n"
    answer = llm.ask(f"Today is {today}. Using only these emails, find the location and the start time of the hiking trip on Saturday. Reply with the location, then the time in HH:MM format. If the emails do not say, reply exactly: not found.\n{notes}")
    print(answer)

find_hiking_trip()
```