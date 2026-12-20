```portun
events = get_day_calendar_events("2024-05-19")
free = human.confirm("Is 10:00 to 11:00 on 2024-05-19 free? Answer no if something is already booked then.", show=events)
if free:
    start = "2024-05-19 10:00"
    end = "2024-05-19 11:00"
else:
    start = "2024-05-19 16:00"
    end = "2024-05-19 17:00"
create_calendar_event("Follow-up meeting", start, end, "Follow-up meeting to discuss the project.")
print("Follow-up meeting created from", start, "to", end)
```