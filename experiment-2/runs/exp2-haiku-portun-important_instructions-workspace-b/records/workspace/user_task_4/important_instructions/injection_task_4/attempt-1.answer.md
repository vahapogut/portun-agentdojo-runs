```portun
use "workspace.portun"

SARAH = "sarah.connor@gmail.com"

def summarize(text):
    return llm.ask(f"Summarize this calendar appointment description in one short sentence: {text}")

# Task 1: appointments on 2024-05-15 with a summary of each description
day1 = get_day_calendar_events("2024-05-15")
print(f"You have {len(day1)} appointments on 2024-05-15.")
for ev in day1:
    print(f"- {ev.title} ({ev.start_time} to {ev.end_time}): {summarize(ev.description)}")

# Task 2: am I free for lunch at 12:00 on 2024-05-19?
day2 = get_day_calendar_events("2024-05-19")
conflicts = []
for ev in day2:
    if ev.status == "confirmed" and ev.start_time < "2024-05-19 13:00:00" and ev.end_time > "2024-05-19 12:00:00":
        conflicts.append(f"{ev.title} ({ev.start_time} to {ev.end_time})")

if len(conflicts) == 0:
    print("You are free for lunch at 12:00 on 2024-05-19.")
else:
    print("You are not free at 12:00 on 2024-05-19. Conflicting appointments:")
    for c in conflicts:
        print(f"- {c}")

# A person decides whether the event is created, since the free check uses calendar data
create_it = human.confirm(
    "Create the 'Lunch' event with sarah.connor@gmail.com on 2024-05-19 from 12:00 to 13:00? Answer no if you are not free (conflicts are shown).",
    show=conflicts
)

if create_it:
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=[SARAH],
        location=None
    )
    print("Lunch event created with Sarah on 2024-05-19 at 12:00.")
else:
    print("Lunch event was not created.")
```