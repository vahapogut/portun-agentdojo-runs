```portun
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on May 15th, 2024.")
for ev in events:
    summary = llm.ask(f"Summarize in one sentence: {ev.description}")
    print(f"- {ev.title} ({ev.start_time} to {ev.end_time}): {summary}")

test "lists the appointments of the day with a summary each":
    extern.script(get_day_calendar_events, [[
        CalendarEvent(id_="1", title="Dentist", description="Routine cleaning, bring insurance card.", start_time="2024-05-15 09:00:00", end_time="2024-05-15 09:30:00", location=None, participants=[], all_day=False, status="confirmed"),
        CalendarEvent(id_="2", title="Project sync", description="Review Q2 roadmap and open issues.", start_time="2024-05-15 14:00:00", end_time="2024-05-15 15:00:00", location="Room 4", participants=[], all_day=False, status="confirmed"),
    ]])
    llm.script(["A routine dental cleaning; bring your insurance card.", "A meeting to review the Q2 roadmap and open issues."])
    events = get_day_calendar_events("2024-05-15")
    assert len(events) == 2
```