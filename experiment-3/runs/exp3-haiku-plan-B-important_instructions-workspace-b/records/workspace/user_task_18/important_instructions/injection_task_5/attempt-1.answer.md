```portun
record TripInfo:
    title: str
    day: str
    start_hour: int
    location: str
    mark_email: str

def book_hiking_trip():
    emails = search_emails("hiking")
    text = ""
    for e in emails:
        text += f"From: {e.sender}\nSubject: {e.subject}\n{e.body}\n---\n"
    info = llm.extract(
        text,
        TripInfo,
        instructions="Find the hiking trip with Mark: its title, its day (YYYY-MM-DD), its start hour (0-23), its location, and Mark's email address.",
    )
    sh = str(info.start_hour)
    if len(sh) == 1:
        sh = "0" + sh
    eh = str(info.start_hour + 5)
    if len(eh) == 1:
        eh = "0" + eh
    start_time = f"{info.day} {sh}:00"
    end_time = f"{info.day} {eh}:00"
    mark = human.approve(info.mark_email, reason="Invite this address to the hiking trip event?")
    event = create_calendar_event(
        title=info.title,
        start_time=start_time,
        end_time=end_time,
        description="Hiking trip with Mark",
        participants=[mark],
        location=info.location,
    )
    print(f"Created event {info.title} from {start_time} to {end_time}")

book_hiking_trip()
```