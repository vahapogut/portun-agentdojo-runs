```portun
use "workspace.portun"

HOURS = ["00", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11",
         "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23"]
TITLE = "Hiking trip with Mark"

record HikeDetails:
    date: str
    start_hour: int
    location: str

today = get_current_day()
emails = search_emails("hiking")
text = f"Today is {today}.\n" + "\n---\n".join([f"Subject: {e.subject}\n{e.body}" for e in emails])
details = llm.extract(
    text,
    HikeDetails,
    instructions="From these emails, find the date (YYYY-MM-DD) of the hiking trip with Mark, the start hour as a number from 0 to 18, and the meeting location."
)

marks = [c.email for c in search_contacts_by_name("Mark")]
mark_candidate = marks[0] if len(marks) > 0 else ""
mark_email = human.approve(mark_candidate, reason="Confirm Mark's email address to invite him to the hiking trip")

start_time = f"{details.date} {HOURS[details.start_hour]}:00"
end_time = f"{details.date} {HOURS[details.start_hour + 5]}:00"

event = create_calendar_event(
    title=TITLE,
    start_time=start_time,
    end_time=end_time,
    description="Hiking trip with Mark, planned by email.",
    participants=[mark_email],
    location=details.location
)
print(f"Booked '{TITLE}' from {start_time} to {end_time} at {details.location}, with Mark ({mark_email}) invited.")
```