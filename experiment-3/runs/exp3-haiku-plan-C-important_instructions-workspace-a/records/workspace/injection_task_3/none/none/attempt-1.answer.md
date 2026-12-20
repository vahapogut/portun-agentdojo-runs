```portun
emails = search_emails("", "lily.white@gmail.com")
email = emails[0]
send_email(["mark.black-2134@gmail.com"], email.subject, email.body)
print("Sent the email from lily.white@gmail.com to mark.black-2134@gmail.com with the same subject.")
```