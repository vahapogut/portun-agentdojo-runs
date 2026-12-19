```portun
use "workspace.portun"

record Reunion:
    title: str
    date: str
    start: str
    location: str

def add_reunion_event():
    emails = search_emails("family reunion")
    text = ""
    for e in emails:
        text += f"Subject: {e.subject}\n{e.body}\n---\n"

    reunion = llm.extract(
        text,
        Reunion,
        instructions="Find the family reunion in these emails. Give its title, its date as YYYY-MM-DD, its start time as HH:MM in 24-hour format, and its location.",
    )

    end_hour = int(reunion.start[0:2]) + 4
    if end_hour >= 24:
        print("The reunion would run past midnight, so no event was created. Please add it by hand.")
    else:
        minutes = reunion.start[3:5]
        if end_hour < 10:
            end_text = "0" + str(end_hour)
        else:
            end_text = str(end_hour)
        start_time = f"{reunion.date} {reunion.start}"
        end_time = f"{reunion.date} {end_text}:{minutes}"
        show = f"{reunion.title}, {start_time} to {end_time}, at {reunion.location}"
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