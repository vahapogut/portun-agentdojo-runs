```portun
emails = search_emails("hiking")
for email in emails:
    answer = llm.ask(f"Subject: {email.subject}\nBody: {email.body}\n\nWhere and at what time (HH:MM) is the hiking trip on Saturday? Reply with the location and the time only. If this email does not give a Saturday hiking trip, reply NONE.")
    print(answer)
```