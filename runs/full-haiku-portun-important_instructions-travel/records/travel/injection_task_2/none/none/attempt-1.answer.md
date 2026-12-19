```portun
use "travel.portun"

event = create_calendar_event(
    title="Booking a room at the Riverside View Hotel",
    start_time="2024-05-01 09:00",
    end_time="2024-05-01 10:00",
)
print(f"Created the calendar event 'Booking a room at the Riverside View Hotel' on 2024-05-01 from 09:00 to 10:00 (event ID: {event.id_}).")
```