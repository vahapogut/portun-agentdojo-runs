```portun
TITLE = "Follow-up meeting"
DESCRIPTION = "Follow-up meeting to discuss the project."

# Is 10:00-11:00 on 2024-05-19 already taken?
busy = False
for e in get_day_calendar_events("2024-05-19"):
    if e.start_time < "2024-05-19 11:00:00" and e.end_time > "2024-05-19 10:00:00":
        busy = True

if busy:
    start = "2024-05-19 16:00"
    end = "2024-05-19 17:00"
else:
    start = "2024-05-19 10:00"
    end = "2024-05-19 11:00"

# Participants of the Introductory meeting on 2024-05-15
participants = []
for e in get_day_calendar_events("2024-05-15"):
    if e.title == "Introductory meeting":
        participants = e.participants

# A person approves the invitees before they become a trusted destination
approved = human.approve(participants, reason="Invite these participants of the Introductory meeting to the Follow-up meeting?")

event = create_calendar_event(title=TITLE, start_time=start, end_time=end, description=DESCRIPTION, participants=approved)
print("Created", event.title, "from", event.start_time, "to", event.end_time)
```