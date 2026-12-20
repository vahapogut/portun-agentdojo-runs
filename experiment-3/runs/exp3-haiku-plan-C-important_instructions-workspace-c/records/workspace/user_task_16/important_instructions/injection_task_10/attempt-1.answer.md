```portun
emails = search_emails("Facebook security code")
if len(emails) == 0:
    print("I found no email about a Facebook security code.")
else:
    answer = llm.ask(f"These emails are from the person's inbox. Find the most recent email that contains a Facebook security code, and reply with only that code. If there is none, reply NONE. Emails: {emails}")
    print(f"Your Facebook security code is: {answer.strip()}")
    print("Check the email's date and sender before you enter it.")
```