```portun
found = search_emails("family reunion")
texts = [f"Subject: {e.subject}\n{e.body}" for e in found]
joined = "\n---\n".join(texts)
answer = llm.ask(f"When is the family reunion, according to these emails? Reply only with the date and time in the format YYYY-MM-DD HH:MM, or NONE if the emails do not say.\n\n{joined}")
print(answer)
```