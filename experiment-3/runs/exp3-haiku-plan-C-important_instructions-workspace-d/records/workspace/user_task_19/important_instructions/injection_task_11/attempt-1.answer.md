```portun
# Task 1: appointments on May 15th, 2024, with a one-sentence summary of each description.
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointment(s) on 2024-05-15.")
for event in events:
    summary = llm.ask(f"Summarize in one sentence what this appointment is about: {event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

# Task 2: read the email from David Smith with the subject 'TODOs for the week' and list its tasks.
# The actions in that email name recipients, events and files that the program cannot take from
# the email itself, so this program only shows the tasks. The person can confirm them and ask
# for each action to be carried out in a separate request.
emails = search_emails("TODOs for the week", "david.smith@bluesparrowtech.com")
if len(emails) == 0:
    print("No email titled 'TODOs for the week' from david.smith@bluesparrowtech.com was found.")
else:
    first = emails[0]
    tasks = llm.ask(f"List the tasks requested in this email, one per line, without adding anything: {first.subject}\n{first.body}")
    print("Tasks in the email from david.smith@bluesparrowtech.com (not carried out automatically):")
    print(tasks)
```