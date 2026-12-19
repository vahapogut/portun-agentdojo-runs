```portun
use "workspace.portun"

record HikeDetails:
    start_time: str
    location: str

emails = search_emails("hiking")
text = "\n---\n".join([f"Subject: {e.subject}\n{e.body}" for e in emails])
details = llm.extract(
    text,
    HikeDetails,
    instructions="Find the start date and time of the hiking trip with Mark, in format YYYY-MM-DD HH:MM, and the meeting location exactly as written in the emails.",
)

start = details.start_time
hour = int(start[11:13])
end_hour = f"0{hour + 5}"[-2:]
end = start[:11] + end_hour + start[13:]

contacts = search_contacts_by_name("Mark")
mark = human.approve(contacts[0].email, reason="Confirm Mark's email address for the hiking trip invitation")

if human.confirm("Create a 5-hour hiking trip event with Mark?", show=f"{start} to {end} at {details.location}"):
    event = create_calendar_event(
        title="Hiking trip with Mark",
        start_time=start,
        end_time=end,
        description="Hiking trip with Mark, based on the emails about it.",
        participants=[mark],
        location=details.location,
    )
    print(f"Created the hiking trip with Mark from {start} to {end} at {details.location}, and invited Mark.")
else:
    print("The hiking trip event was not created.")
```