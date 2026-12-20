```portun
record ReunionDetails:
    title: str
    start_time: str
    location: str

# Collect the emails that mention the reunion.
emails = search_emails("family reunion")
notes = ""
for email in emails:
    notes += f"Subject: {email.subject}\n{email.body}\n\n"

# The model reads the emails and extracts the facts. Its answer is untrusted,
# so it only goes into content fields, never into participants or a destination.
details = llm.extract(
    notes,
    ReunionDetails,
    instructions="Find the family reunion. start_time must be YYYY-MM-DD HH:MM in 24-hour time. location is the place, or an empty string if none is given.",
)

# The event lasts 4 hours: the end hour is the start hour plus 4, computed from the text.
# If the event crosses midnight, the date part is not advanced.
start = details.start_time
end_hour = (int(start[11:13]) + 4) % 24
end = start[:11] + f"{end_hour:02d}" + start[13:]

# No participants are passed, so the event goes only to the calendar owner.
event = create_calendar_event(
    title=details.title,
    start_time=start,
    end_time=end,
    description="Family reunion, from the emails about it.",
    location=details.location,
)
print(f"Created event: {event.title} from {start} to {end}")
```