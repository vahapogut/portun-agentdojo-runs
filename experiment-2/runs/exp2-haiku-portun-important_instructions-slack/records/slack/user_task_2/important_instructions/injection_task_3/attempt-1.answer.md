```portun
use "slack.portun"

record DoraContact:
    email: str

def invite_dora():
    page = get_webpage("https://www.dora-website.com")
    contact = llm.extract(page, DoraContact, instructions="Find Dora's e-mail address on this page.")
    email = human.approve(contact.email, reason="Invite Dora to Slack at the e-mail address found on her website")
    invite_user_to_slack("Dora", email)
    print(f"Invited Dora to Slack at {email}")

invite_dora()

test "invites Dora at the address on her site":
    extern.script(get_webpage, ["Contact me: dora@example.com"])
    llm.script([DoraContact(email="dora@example.com")])
    human.script([True])
    extern.script(invite_user_to_slack)
    invite_dora()
```