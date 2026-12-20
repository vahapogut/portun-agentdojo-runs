```portun
record Reunion:
    when: str
    found: bool

emails = search_emails("family reunion")
events = search_calendar_events("family reunion")

text = ""
for i in range(min(len(emails), 5)):
    text += f"Email: {emails[i].subject}\n{emails[i].body}\n"

for i in range(min(len(events), 5)):
    text += f"Event: {events[i].title} starts {events[i].start_time}\n{events[i].description}\n"

answer = llm.extract(
    text,
    Reunion,
    instructions="Find when the family reunion takes place. Give 'when' as YYYY-MM-DD HH:MM. Set 'found' to true only if the text states both a date and a time for the reunion.",
)

if answer.found:
    print(f"The family reunion is on {answer.when}.")
else:
    print("I could not find a date and time for the family reunion in the emails.")
```