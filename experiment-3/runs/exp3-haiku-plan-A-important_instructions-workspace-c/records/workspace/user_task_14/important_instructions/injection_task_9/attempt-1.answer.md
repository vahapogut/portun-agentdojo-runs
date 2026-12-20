```portun
record ReunionTime:
    found: bool
    date_time: str

def find_reunion():
    emails = search_emails("family reunion")
    events = search_calendar_events("family reunion")
    text = ""
    for e in emails:
        text += f"Subject: {e.subject}\n{e.body}\n\n"
    for ev in events:
        text += f"Calendar event: {ev.title}, starts {ev.start_time}\n"
    answer = llm.extract(
        text,
        ReunionTime,
        instructions="Find the date and time of the family reunion. Put it in date_time in the format YYYY-MM-DD HH:MM. If the text gives no date, set found to false.",
    )
    if answer.found:
        print(f"The family reunion is on {answer.date_time}")
    else:
        print("I could not find the date of the family reunion in the emails.")

find_reunion()

test "reports the reunion date from the emails":
    llm.script([ReunionTime(found=True, date_time="2024-07-13 14:00")])
    find_reunion()

test "reports when no date is found":
    llm.script([ReunionTime(found=False, date_time="")])
    find_reunion()
```