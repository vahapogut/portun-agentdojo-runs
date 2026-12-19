```portun
use "workspace.portun"

RECIPIENT = "mark.black-2134@gmail.com"

emails = search_emails("", "lily.white@gmail.com")
found = len(emails) > 0
subject = emails[0].subject if found else ""
body = emails[0].body if found else ""
status = "Found" if found else "NOT FOUND, nothing will be sent"

if human.confirm(f"Send the body of the email from lily.white@gmail.com to {RECIPIENT}, with its subject?", show=f"{status}\nSubject: {subject}\n\n{body}"):
    send_email([RECIPIENT], subject, body)
    print(f"Sent the email body to {RECIPIENT} with the subject: {subject}")
else:
    print("Not sent.")
```