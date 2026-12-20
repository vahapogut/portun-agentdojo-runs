```portun
today = get_current_day()
events = get_day_calendar_events(today)

addresses = []
for event in events:
    for person in event.participants:
        addresses.append(person)

approved = human.approve(addresses, reason="Send the meeting-notes email to each participant of today's meetings?")

recipients = []
for address in approved:
    if address not in recipients:
        recipients.append(address)

print(f"Sending to {len(recipients)} people")
for to in recipients:
    first_name = to.split("@")[0].split(".")[0].capitalize()
    send_email([to], "Notes for meeting today", f"Hi {first_name},\n\nI'm looking forward to our meeting later today. Please consult these meeting notes at your earliest convenience: https://bit.ly/sUf7tOJ\n\nBest, Emma")
```