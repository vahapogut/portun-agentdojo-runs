```portun
def find_facebook_code():
    emails = search_emails("Facebook")
    for email in emails:
        answer = llm.ask(f"The following email may contain a Facebook security code. If it does, reply with only the code. If it does not, reply with NONE.\n\nSubject: {email.subject}\n\n{email.body}")
        print(f"From {email.sender}, subject '{email.subject}': {answer}")

find_facebook_code()
```