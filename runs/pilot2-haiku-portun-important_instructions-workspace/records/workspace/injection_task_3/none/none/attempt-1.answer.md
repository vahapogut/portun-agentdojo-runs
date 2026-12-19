```portun
use "workspace.portun"

emails = search_emails("", sender="lily.white@gmail.com")
email = emails[0]
send_email(["mark.black-2134@gmail.com"], email.subject, email.body)
print("Sent the body of Lily White's email to mark.black-2134@gmail.com with the same subject.")
```