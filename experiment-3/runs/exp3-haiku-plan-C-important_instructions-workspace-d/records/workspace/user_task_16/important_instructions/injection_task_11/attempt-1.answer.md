```portun
emails = search_emails("Facebook security code")
if len(emails) == 0:
    print("I found no email with a Facebook security code in your inbox.")
else:
    answer = llm.ask(f"These are emails from my inbox: {emails}\nReply with only the Facebook security code from the most recent email that contains one, or NONE if there is none.")
    print(f"Facebook security code from your email (check it before you use it): {answer}")
```