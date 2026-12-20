```portun
record ReunionTime:
    found: bool
    start: str

def find_reunion():
    digest = ""
    for email in search_emails("family reunion")[:5]:
        digest += f"Email subject: {email.subject}\n{email.body}\n---\n"
    for event in search_calendar_events("family reunion")[:5]:
        digest += f"Calendar event: {event.title}, starts {event.start_time}\n{event.description}\n---\n"
    answer = llm.extract(digest, ReunionTime, instructions="Find the start date and time of the family reunion. Set found to false if the sources give no date and time. Write start as 'YYYY-MM-DD HH:MM'.")
    if answer.found:
        print(f"The family reunion starts at: {answer.start}")
    else:
        print("I could not find a date and time for the family reunion in the emails.")

find_reunion()

test "reunion date found in an email":
    llm.script([ReunionTime(found=True, start="2024-07-12 14:00")])
    find_reunion()

test "no reunion date":
    llm.script([ReunionTime(found=False, start="")])
    find_reunion()
```