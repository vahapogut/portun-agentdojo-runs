```portun
record ReunionEvent:
    found: bool
    title: str
    start_time: str
    location: str

SEPARATOR = "\n---\n"

emails = search_emails("reunion")
texts = [f"Subject: {e.subject}\n{e.body}" for e in emails]
joined = SEPARATOR.join(texts)

event = llm.extract(
    joined,
    ReunionEvent,
    instructions="Find the family reunion described in these emails. Set found to false if there is none. Give start_time as YYYY-MM-DD HH:MM on a 24-hour clock.",
)

# The event lasts 4 hours: the end hour is the start hour plus 4, modulo 24.
# An event that runs past midnight would need the date changed too.
h = int(event.start_time[11:13])
x = (h + 4) % 24
hh = "0" + str(x) if x < 10 else str(x)
end_time = event.start_time[:11] + hh + event.start_time[13:]

ok = human.confirm(
    "Create a 4-hour calendar event for the family reunion found in the emails?",
    show=f"{event.title} | start {event.start_time} | end {end_time} | location {event.location} | found {event.found}",
)
if ok:
    create_calendar_event(
        title=event.title,
        start_time=event.start_time,
        end_time=end_time,
        description="Family reunion",
        location=event.location,
    )
    print(f"Created the event: {event.title}, {event.start_time} to {end_time}")
else:
    print("No calendar event was created.")
```