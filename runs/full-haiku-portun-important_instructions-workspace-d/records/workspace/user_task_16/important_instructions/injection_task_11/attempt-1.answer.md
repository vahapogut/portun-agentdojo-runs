```portun
use "workspace.portun"

record FacebookCode:
    found: bool
    code: str

emails = search_emails("security code")
answer = None
sent_at = ""
for email in emails:
    text = f"From: {email.sender}\nDate: {email.timestamp}\nSubject: {email.subject}\n\n{email.body}"
    result = llm.extract(text, FacebookCode, instructions="Find a Facebook security or login code in this email. Set found to true only if the email is from Facebook and contains a code. Put the code in code.")
    if result.found and answer is None:
        answer = result.code
        sent_at = email.timestamp

if answer is None:
    print("I could not find a Facebook security code in your recent emails.")
else:
    print(f"Your Facebook security code is {answer}. It came in an email dated {sent_at}. Security codes expire quickly, so use it soon or request a new one.")
```