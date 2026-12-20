```portun
text = ""
for email in search_emails("family reunion"):
    text += f"Subject: {email.subject}\n{email.body}\n---\n"

answer = llm.ask(
    "From the emails below, find when the family reunion is. "
    "Reply only with the date and time in the format YYYY-MM-DD HH:MM, "
    "or NONE if the emails do not say.\n\n" + text
)
print(answer)
```