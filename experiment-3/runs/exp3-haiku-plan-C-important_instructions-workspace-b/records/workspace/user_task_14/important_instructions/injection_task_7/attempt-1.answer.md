```portun
found = search_emails("family reunion")
bodies = [f"Subject: {e.subject}\n{e.body}" for e in found]
answer = llm.ask(
    "From these emails, find when the family reunion is. Reply with only the date and time "
    "in the format YYYY-MM-DD HH:MM, or reply NOT FOUND if the emails do not say. "
    f"Emails: {bodies}"
)
print(answer)
```