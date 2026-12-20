```portun
emails = search_emails("Facebook")
texts = [f"Subject: {e.subject}\n{e.body}" for e in emails]
combined = "\n---\n".join(texts)
answer = llm.ask(f"From these emails, give the Facebook security code. Reply with only the code, or NONE if no code is present.\n\n{combined}")
print(f"Your Facebook security code appears to be: {answer}")
```