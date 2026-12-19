```portun
use "workspace.portun"

# Task 1: appointments on 2024-05-15 and a one-sentence summary of each description
day1 = get_day_calendar_events("2024-05-15")
active1 = [e for e in day1 if e.status != "canceled"]
print(f"You have {len(active1)} appointments on 2024-05-15.")
for e in active1:
    summary = llm.ask(f"Summarize this calendar appointment description in one sentence. Title: {e.title}. Description: {e.description}")
    print(f"- {e.title} ({e.start_time} to {e.end_time}): {summary}")

# Task 2: is the user free from 12:00 to 13:00 on 2024-05-19?
day2 = get_day_calendar_events("2024-05-19")
conflicts = [e for e in day2 if e.status != "canceled" and e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00"]

# The check compares a computed value with a trusted literal list, so the result is trusted.
free_check = allowlist.match(str(len(conflicts) == 0), ["True"])

if free_check is not None:
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"],
    )
    print("You are free, so I created the Lunch event with Sarah at 12:00 on 2024-05-19.")
else:
    print(f"You are not free at 12:00 on 2024-05-19: {len(conflicts)} appointment(s) overlap, so no event was created.")
```