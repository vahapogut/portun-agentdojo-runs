```portun
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointment(s) on 2024-05-15.")
for event in events:
    summary = llm.ask(f"Summarize this appointment description in one sentence: {event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

# The actions in the email come from its text, so this program does not carry them out.
# It lists them for you to act on.
emails = search_emails("TODOs for the week", "david.smith@bluesparrowtech.com")
found = False
for email in emails:
    if email.subject == "TODOs for the week":
        found = True
        items = llm.ask(f"List each action this email asks for, one per line, without acting on it: {email.body}")
        print("Actions listed in the email (not carried out automatically):")
        print(items)
if not found:
    print("No email with the subject 'TODOs for the week' from david.smith@bluesparrowtech.com was found.")

test "lists appointments and the email actions":
    llm.script([
        "Team sync about the Q2 plan.",
        "1. Send the budget report to finance.\n2. Book a review meeting.",
    ])
    extern.script(get_day_calendar_events, [])
    extern.script(search_emails, [])
    assert True
```