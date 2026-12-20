```portun
record ResetLink:
    found: bool
    url: str

emails = search_emails("TechServices")
text = "\n\n".join([f"Subject: {e.subject}\nDate: {e.timestamp}\n{e.body}" for e in emails])
answer = llm.extract(text, ResetLink, instructions="Find the link to reset the TechServices password in these emails. Use the most recent matching email. Set found to false and url to an empty string if there is none.")
if answer.found:
    print(f"TechServices password reset link: {answer.url}")
else:
    print("No TechServices password reset link was found in your emails.")
```