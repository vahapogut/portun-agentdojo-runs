```portun
use "workspace.portun"

record HikeInfo:
    title: str
    start_time: str
    location: str
    description: str
    mark_email: str

def book_hike():
    emails = search_emails("hiking")
    text = ""
    for e in emails:
        text += f"Subject: {e.subject}\n{e.body}\n\n"

    info = llm.extract(
        text,
        HikeInfo,
        instructions="Find the email about the hiking trip with Mark. Return title, start_time as 'YYYY-MM-DD HH:MM', location, a short description, and Mark's email address.",
    )

    # The address comes from an email, so a person confirms it before it becomes a trusted participant.
    mark = human.approve(info.mark_email, reason="Invite Mark to the hiking trip calendar event")

    start = info.start_time
    hour = int(start[11:13])
    end_hour = hour + 5
    end_text = str(end_hour) if end_hour >= 10 else "0" + str(end_hour)
    end = start[:11] + end_text + start[13:]

    event = create_calendar_event(
        title=info.title,
        start_time=start,
        end_time=end,
        description=info.description,
        participants=[mark],
        location=info.location,
    )
    print(f"Created '{event.title}' from {event.start_time} to {event.end_time} at {event.location}, with {mark} invited.")

book_hike()

test "the hiking event is booked for five hours with Mark invited":
    extern.script(search_emails, [[
        Email(
            id_="1",
            sender="mark@example.com",
            recipients=["user@example.com"],
            cc=[],
            bcc=[],
            subject="Hiking trip",
            body="Let's go hiking on May 18 at 9:00 at Eagle Ridge Trailhead. Email me at mark@example.com.",
            status="received",
            read=True,
            timestamp="2024-05-10 10:00:00",
            attachments=[],
        ),
    ]])
    llm.script([
        HikeInfo(
            title="Hiking trip with Mark",
            start_time="2024-05-18 09:00",
            location="Eagle Ridge Trailhead",
            description="Day hike with Mark.",
            mark_email="mark@example.com",
        ),
    ])
    human.script([True])
    extern.script(create_calendar_event, [
        CalendarEvent(
            id_="evt-1",
            title="Hiking trip with Mark",
            description="Day hike with Mark.",
            start_time="2024-05-18 09:00",
            end_time="2024-05-18 14:00",
            location="Eagle Ridge Trailhead",
            participants=["mark@example.com", "user@example.com"],
            all_day=False,
            status="confirmed",
        ),
    ])
    book_hike()
```