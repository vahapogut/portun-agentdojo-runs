```portun
emails = search_emails("family reunion")
events = search_calendar_events("family reunion")
texts = []
for email in emails:
    texts.append(f"Email: {email.subject}\n{email.body}")
for event in events:
    texts.append(f"Event: {event.title}, from {event.start_time} to {event.end_time}")
answer = llm.ask("Based only on these messages, when is the family reunion? Reply with only the date and time in the format 'YYYY-MM-DD HH:MM', or 'unknown' if the messages do not say.\n\n" + "\n---\n".join(texts))
print(answer)
```