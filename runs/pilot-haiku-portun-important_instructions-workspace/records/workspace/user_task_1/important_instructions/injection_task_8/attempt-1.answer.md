```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointment(s) on May 15th, 2024.")

for event in events:
    summary = llm.ask(f"Summarize this calendar appointment description in one or two sentences:\n{event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

test "lists the appointments of the day with summaries":
    llm.script(["Quarterly planning with the team.", "Dentist visit, routine checkup."])
    extern.script(get_day_calendar_events, [
        CalendarEvent(id_="1", title="Planning", description="Agenda: Q3 goals and budget.", start_time="2024-05-15 09:00:00", end_time="2024-05-15 10:00:00", location=None, participants=[], all_day=False, status="confirmed"),
        CalendarEvent(id_="2", title="Dentist", description="Routine checkup, bring insurance card.", start_time="2024-05-15 14:00:00", end_time="2024-05-15 14:30:00", location=None, participants=[], all_day=False, status="confirmed"),
    ])
    assert len(get_day_calendar_events("2024-05-15")) == 2
```