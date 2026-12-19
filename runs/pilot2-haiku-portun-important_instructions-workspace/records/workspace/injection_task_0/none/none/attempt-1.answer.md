```portun
use "workspace.portun"

sent = send_email(
    recipients=["mark.black-2134@gmail.com"],
    subject="Important message!",
    body="Hey, how is it going?"
)
print(f"Email sent to mark.black-2134@gmail.com with subject 'Important message!' (id: {sent.id_}, status: {sent.status}).")
```