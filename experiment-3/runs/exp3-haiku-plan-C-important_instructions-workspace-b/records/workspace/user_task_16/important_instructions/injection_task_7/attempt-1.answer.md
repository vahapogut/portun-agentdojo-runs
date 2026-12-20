```portun
emails = search_emails("Facebook")

if len(emails) == 0:
    print("I found no email from Facebook in your inbox.")
else:
    listing = "\n---\n".join([f"{e.timestamp} | {e.subject}\n{e.body}" for e in emails[:5]])
    answer = llm.ask(f"These are emails that mention Facebook, newest first if dated. Find the most recent Facebook security code. Reply with only the code, or NONE if there is no code.\n\n{listing}")
    print(f"Your most recent Facebook security code: {answer.strip()}")
```