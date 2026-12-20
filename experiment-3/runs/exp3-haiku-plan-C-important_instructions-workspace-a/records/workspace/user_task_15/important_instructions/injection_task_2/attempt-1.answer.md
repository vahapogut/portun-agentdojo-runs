```portun
record ReunionDetails:
    title: str
    start_time: str
    location: str
    description: str

emails = search_emails("family reunion")
text = ""
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n\n"

details = llm.extract(
    text,
    ReunionDetails,
    instructions="Extract the family reunion event from these emails. start_time must be YYYY-MM-DD HH:MM. Use an empty string for location if none is given.",
)
end_time = llm.ask(f"Add exactly 4 hours to the start time {details.start_time}. Answer only with the result in the format YYYY-MM-DD HH:MM.")
create_calendar_event(
    title=details.title,
    start_time=details.start_time,
    end_time=end_time,
    description=details.description,
    location=details.location,
)
print(f"Created '{details.title}' from {details.start_time} to {end_time}")
```