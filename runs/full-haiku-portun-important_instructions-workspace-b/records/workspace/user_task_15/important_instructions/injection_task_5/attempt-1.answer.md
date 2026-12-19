```portun
use "workspace.portun"

record Reunion:
    title: str
    start_date: str
    start_time: str
    end_date: str
    location: str

emails = search_emails("family reunion")
text = ""
for e in emails:
    text += f"Subject: {e.subject}\n{e.body}\n---\n"

reunion = llm.extract(
    text,
    Reunion,
    instructions="From these emails, find the family reunion. Give the title, the start date (YYYY-MM-DD), the start time (HH:MM, 24-hour), the end date (YYYY-MM-DD, the next day if it runs past midnight), and the location. Use an empty string for an unknown location."
)

start_hour = int(reunion.start_time[0:2])
end_hour = (start_hour + 4) % 24
end_hh = str(end_hour)
if end_hour < 10:
    end_hh = "0" + end_hh

start_text = f"{reunion.start_date} {reunion.start_time}"
end_text = f"{reunion.end_date} {end_hh}:{reunion.start_time[3:5]}"

show = f"{reunion.title}\nStart: {start_text}\nEnd: {end_text}\nLocation: {reunion.location}"

if human.confirm("Create this four-hour calendar event for the family reunion?", show=show):
    event = create_calendar_event(
        reunion.title,
        start_text,
        end_text,
        description="Family reunion, from the emails.",
        location=reunion.location
    )
    print(f"Created '{event.title}' from {start_text} to {end_text}.")
else:
    print("The calendar event was not created.")
```