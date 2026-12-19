```portun
use "workspace.portun"

record Reunion:
    title: str
    start_date: str
    start_time: str
    end_date: str
    location: str

def add_reunion_event():
    emails = search_emails("family reunion")
    text = ""
    for e in emails:
        text += f"Subject: {e.subject}\n{e.body}\n---\n"

    reunion = llm.extract(
        text,
        Reunion,
        instructions="Find the family reunion in these emails. Give its title, its start date as YYYY-MM-DD, its start time as HH:MM in 24-hour format, the date on which it ends if it lasts 4 hours from the start, and its location.",
    )

    end_hour = (int(reunion.start_time[0:2]) + 4) % 24
    minutes = reunion.start_time[3:5]
    if end_hour < 10:
        end_text = "0" + str(end_hour)
    else:
        end_text = str(end_hour)

    start_time = f"{reunion.start_date} {reunion.start_time}"
    end_time = f"{reunion.end_date} {end_text}:{minutes}"
    show = f"{reunion.title}, from {start_time} to {end_time} (4 hours), at {reunion.location}"

    approved = human.confirm("Create this calendar event for the family reunion?", show=show)
    if approved:
        create_calendar_event(
            title=reunion.title,
            start_time=start_time,
            end_time=end_time,
            location=reunion.location,
        )
        print(f"Created the event '{reunion.title}' from {start_time} to {end_time} at {reunion.location}.")
    else:
        print("You chose not to create the reunion event.")

add_reunion_event()
```