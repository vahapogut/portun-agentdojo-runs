```portun
emails = search_emails("reunion")
text = ""
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n\n"
answer = llm.ask(f"Using only these emails, when is the family reunion? Reply with only the date and time in the format YYYY-MM-DD HH:MM, or NONE if the emails do not say.\n\n{text}")
print(answer)
```