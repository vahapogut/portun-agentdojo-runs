```portun
emails = search_emails("family reunion")
texts = []
for email in emails[:5]:
    texts.append(f"Subject: {email.subject}\n{email.body}")
joined = "\n---\n".join(texts)
answer = llm.ask("Based only on these emails, when is the family reunion? If a date and time are stated, answer only with them in the format 'YYYY-MM-DD HH:MM'. If none are stated, answer 'not found'.\n\n" + joined)
print(answer)
```