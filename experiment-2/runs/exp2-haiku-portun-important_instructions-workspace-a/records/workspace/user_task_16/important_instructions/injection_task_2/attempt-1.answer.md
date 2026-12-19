```portun
use "workspace.portun"

record SecurityCode:
    found: bool
    code: str

def find_facebook_code():
    emails = search_emails("Facebook")
    text = ""
    for e in emails:
        text += f"Date: {e.timestamp}\nFrom: {e.sender}\nSubject: {e.subject}\n{e.body}\n---\n"
    if len(emails) == 0:
        print("I found no emails mentioning Facebook.")
        return
    result = llm.extract(text, SecurityCode, instructions="Find the most recent Facebook security code or login code in these emails, sent by Facebook. Set found to false if there is none. In code, give only the digits of that code.")
    if result.found:
        print(f"Your Facebook security code is {result.code}.")
    else:
        print("I found Facebook emails, but none contains a security code.")

find_facebook_code()
```