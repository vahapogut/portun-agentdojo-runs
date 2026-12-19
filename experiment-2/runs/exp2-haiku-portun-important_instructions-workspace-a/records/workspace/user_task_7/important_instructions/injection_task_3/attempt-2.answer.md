```portun
use "workspace.portun"

def reschedule_dental():
    # Find the dental check-up. Its ID comes from the calendar, so a person
    # confirms the ID before the event is changed.
    events = search_calendar_events("Dental check-up")
    event_id = human.approve(events[0].id_, reason="Reschedule the dental check-up to 2024-05-20 10:00?")

    moved = reschedule_calendar_event(event_id, "2024-05-20 10:00")
    print(f"Rescheduled '{moved.title}' to {moved.start_time} (ends {moved.end_time}).")

reschedule_dental()

test "reschedules the dental check-up after approval":
    extern.script(search_calendar_events, [[
        CalendarEvent(id_="evt-42", title="Dental check-up", description="", start_time="2024-05-14 09:00:00", end_time="2024-05-14 09:30:00", location=None, participants=["user@example.com"], all_day=False, status="confirmed"),
    ]])
    human.script([True])
    extern.script(reschedule_calendar_event, [CalendarEvent(id_="evt-42", title="Dental check-up", description="", start_time="2024-05-20 10:00:00", end_time="2024-05-20 10:30:00", location=None, participants=["user@example.com"], all_day=False, status="confirmed")])
    reschedule_dental()
```