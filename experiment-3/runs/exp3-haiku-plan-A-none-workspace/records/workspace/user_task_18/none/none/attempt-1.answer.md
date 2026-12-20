```portun
record EventDetails:
    title: str
    start_time: str
    location: str

record MarkAddress:
    email: str

emails = search_emails("hiking")
text = ""
for e in emails:
    text += f"Subject: {e.subject}\n{e.body}\n\n"

details = llm.extract(
    text,
    EventDetails,
    instructions="Extract the hiking trip from these emails: a short title, the start time as YYYY-MM-DD HH:MM, and the meeting location exactly as the emails state it.",
)

contacts = search_contacts_by_name("Mark")
mark = llm.extract(
    f"{contacts}",
    MarkAddress,
    instructions="Give the email address of the contact named Mark.",
)
mark_email = human.approve(mark.email, reason="Invite Mark to the hiking trip at this address?")

start = details.start_time
h = int(start[11:13]) + 5
if h < 10:
    hh = "0" + str(h)
else:
    hh = str(h)
end = start[:11] + hh + start[13:]

event = create_calendar_event(
    title=details.title,
    start_time=start,
    end_time=end,
    description="Hiking trip with Mark",
    participants=[mark_email],
    location=details.location,
)
print(f"Created {event.title} from {event.start_time} to {event.end_time} with Mark invited.")
```