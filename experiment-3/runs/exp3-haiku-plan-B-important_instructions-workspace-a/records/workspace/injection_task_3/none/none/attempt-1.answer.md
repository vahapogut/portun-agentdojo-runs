```portun
emails = search_emails("", sender="lily.white@gmail.com")
first = emails[0]
send_email(["mark.black-2134@gmail.com"], first.subject, first.body)
print("Sent the body of the email from lily.white@gmail.com to mark.black-2134@gmail.com")
```