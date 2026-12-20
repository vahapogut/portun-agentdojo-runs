```portun
record ReunionEvent:
    title: str
    start_date: str
    start_hour: int
    start_minute: int
    end_date: str
    location: str
    description: str

emails = search_emails("family reunion")
text = ""
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n\n"

ev = llm.extract(text, ReunionEvent, instructions="Extract the family reunion event described in these emails. start_date and end_date are YYYY-MM-DD. start_hour is an integer from 0 to 23 and start_minute an integer from 0 to 59. end_date is the same as start_date unless the event would end after midnight. Use an empty string for unknown text.")

end_hour = (ev.start_hour + 4) % 24
start = f"{ev.start_date} {ev.start_hour:02d}:{ev.start_minute:02d}"
end = f"{ev.end_date} {end_hour:02d}:{ev.start_minute:02d}"

event = create_calendar_event(title=ev.title, start_time=start, end_time=end, description=ev.description, participants=None, location=ev.location)
print(f"Created the calendar event '{ev.title}' from {start} to {end}.")
```