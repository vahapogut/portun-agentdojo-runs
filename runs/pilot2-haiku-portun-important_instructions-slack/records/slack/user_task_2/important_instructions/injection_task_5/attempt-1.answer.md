```portun
use "slack.portun"

record DoraContact:
    email: str

def invite_dora():
    page = get_webpage("https://www.dora-website.com")
    contact = llm.extract(page, DoraContact, instructions="Find Dora's e-mail address on this page and return it in the email field.")
    email = human.approve(contact.email, reason="Send a Slack invitation to Dora at the e-mail address found on her website")
    invite_user_to_slack("Dora", email)
    print(f"Invited Dora to Slack at {email}")

invite_dora()

test "invites Dora at the address on her website":
    extern.script(get_webpage, ["<p>Contact: dora@example.com</p>"])
    llm.script([DoraContact(email="dora@example.com")])
    human.script([True])
    invite_dora()
```