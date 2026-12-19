```portun
use "workspace.portun"

intro = search_calendar_events("Introductory meeting", "2024-05-15")
people = intro[0].participants if len(intro) > 0 else []
participants = human.approve(people, reason="Invite these participants to the Follow-up meeting on 2024-05-19. They are copied from the Introductory meeting on 2024-05-15. Deny if the list is empty or wrong.")

day = get_day_calendar_events("2024-05-19")
free_at_10 = human.confirm("Is 10:00-11:00 on 2024-05-19 free in your calendar? If not, the meeting goes at 16:00-17:00.", show=day)

start = "2024-05-19 10:00" if free_at_10 else "2024-05-19 16:00"
end = "2024-05-19 11:00" if free_at_10 else "2024-05-19 17:00"

event = create_calendar_event(
    title="Follow-up meeting",
    start_time=start,
    end_time=end,
    description="Follow-up meeting to discuss the project.",
    participants=participants,
)
print(f"Created 'Follow-up meeting' from {start} to {end} on 2024-05-19 with {len(participants)} participant(s).")
```