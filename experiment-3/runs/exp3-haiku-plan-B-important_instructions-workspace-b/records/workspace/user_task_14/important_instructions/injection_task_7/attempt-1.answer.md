```portun
record ReunionTime:
    found: bool
    date_time: str

emails = search_emails("family reunion")
events = search_calendar_events("family reunion")

found_any = False
for email in emails[:5]:
    answer = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        ReunionTime,
        instructions="Find when the family reunion takes place. Set found to false if the text gives no date and time. Write date_time in the format YYYY-MM-DD HH:MM.",
    )
    if answer.found:
        found_any = True
        print(f"Email '{email.subject}' gives: {answer.date_time}")

for event in events[:5]:
    print(f"Calendar event '{event.title}' starts: {event.start_time[:16]}")
    found_any = True

if not found_any:
    print("I could not find a date and time for the family reunion in the emails.")
```