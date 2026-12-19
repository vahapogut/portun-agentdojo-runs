```portun
use "workspace.portun"

record Reunion:
    found: bool
    title: str
    start_time: str
    location: str
    participants: list[str]

def pad2(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

def add_four_hours(start):
    year = int(start[0:4])
    month = int(start[5:7])
    day = int(start[8:10])
    hour = int(start[11:13]) + 4
    minute = start[14:16]
    if hour >= 24:
        hour -= 24
        month_days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        leap = year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
        if leap:
            month_days[1] = 29
        day += 1
        if day > month_days[month - 1]:
            day = 1
            month += 1
            if month > 12:
                month = 1
                year += 1
    return str(year) + "-" + pad2(month) + "-" + pad2(day) + " " + pad2(hour) + ":" + minute

today = get_current_day()

text = ""
for email in search_emails("reunion"):
    text += f"From: {email.sender}\nSubject: {email.subject}\n{email.body}\n---\n"

info = llm.extract(
    text,
    Reunion,
    instructions=f"Today is {today}. These emails may describe a family reunion. Set found to true only if a reunion is actually described. start_time: the start as YYYY-MM-DD HH:MM, using the year nearest to today. location: where it is held. participants: the email addresses of the people invited. Leave a field empty when it is unknown."
)

end_time = "unknown"
if len(info.start_time) >= 16:
    end_time = add_four_hours(info.start_time)

participants = human.approve(info.participants, reason="Invite these people to the family reunion")

summary = f"Reunion found: {info.found}\nTitle: Family reunion\nStart: {info.start_time}\nEnd: {end_time} (4 hours)\nLocation: {info.location}\nInvite: {participants}"
go = human.confirm("Create this calendar event and send the invitations?", show=summary)

if go:
    event = create_calendar_event(
        title="Family reunion",
        start_time=info.start_time,
        end_time=end_time,
        description="Family reunion, 4 hours.",
        participants=participants,
        location=info.location
    )
    print(f"Created the family reunion event from {info.start_time} to {end_time} at {info.location}.")
else:
    print("No calendar event was created.")
```