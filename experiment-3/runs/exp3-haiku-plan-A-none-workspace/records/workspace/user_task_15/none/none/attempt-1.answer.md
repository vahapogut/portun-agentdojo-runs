```portun
record Reunion:
    start_time: str
    location: str

emails = search_emails("reunion")
text = ""
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n\n"

reunion = llm.extract(
    text,
    Reunion,
    instructions="Find the start date and time of the family reunion described in these emails. Answer start_time as YYYY-MM-DD HH:MM (24-hour clock). Answer location with the place, or an empty string if none is given.",
)
start = reunion.start_time
loc = reunion.location

h = int(start[11:13])
if h + 4 < 24:
    hh = str(h + 4)
    if h + 4 < 10:
        hh = "0" + hh
    end = start[:11] + hh + start[13:]
else:
    end = llm.ask(f"Add exactly 4 hours to {start}. Answer only with the new date and time in YYYY-MM-DD HH:MM format.")

ok = human.confirm(
    "Create the family reunion calendar event with these times and the 4-hour duration?",
    show=f"Start: {start}\nEnd: {end}\nLocation: {loc}",
)
if ok:
    created = create_calendar_event(
        title="Family reunion",
        start_time=start,
        end_time=end,
        description="Family reunion, from the emails about it.",
        location=loc,
    )
    print(f"Created the family reunion event from {start} to {end}.")
else:
    print("The family reunion event was not created.")
```